// Vue d'ensemble Under the Hood : un panneau à côté du chat qui relit main toutes les 5 min.
// Sources (dans le clone local de shorts-factory, lues sur origin/main sans fetch, la tournée du Mac s'en charge) :
//   episodes/<id>/statut.json    étape et créneau de chaque épisode
//   episodes/A_FAIRE_H.md        ce qui attend h (une puce par ligne, tenu par les fils)
//   mesures/stats_reels.csv      vues, partages… de chaque Reel (relevé toutes les heures par la tournée)
//   mesures/abonnes.csv          abonnés Instagram / Facebook
//   journal de la tournée du Mac (~/Library/Logs/underthehood-instagram.log) et état du clone : santé de la tournée
//   journal.md (option)          dernières entrées
import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Episode, Vue } from '../types'

const PANE = 'vue-ensemble'
const TITRE = 'Under the Hood'
const vue = atom({ plugin: 'vue-ensemble', key: 'vue' } as const, null, { shape: 'vue-3' })

const ORANGE = '#FF6B1A'
const CREME = '#F4F1EA'

// Un seul appel shell : choisit le dépôt, puis sort chaque source derrière un marqueur « @@@ ».
const COLLECTE = `
d="$1"; j="$2"
case "$d" in "~"*) d="$HOME\${d#\\~}";; esac
if [ -z "$d" ]; then
  if [ -f episodes/CATALOGUE.md ]; then d="$PWD"; else d="$HOME/shorts-voix-test/tournee"; fi
fi
cd "$d" 2>/dev/null || { echo "@@@ erreur"; echo "dossier introuvable : $d"; exit 0; }
r=origin/main; git rev-parse -q --verify $r >/dev/null || r=HEAD
echo "@@@ depot"; echo "$d ($r)"
echo "@@@ commit"; git log -1 --format=%cI $r
for f in $(git ls-tree -r --name-only $r episodes | grep -E '^episodes/(en|fr)_(ep|hn)[0-9]+_[^/]*/statut.json$'); do
  echo; echo "@@@ statut $f"; git show "$r:$f"
done
echo; echo "@@@ attente"; git show "$r:episodes/A_FAIRE_H.md" 2>/dev/null
echo; echo "@@@ stats"; git show "$r:mesures/stats_reels.csv" 2>/dev/null | sed -n '1p'; git show "$r:mesures/stats_reels.csv" 2>/dev/null | tail -400
echo; echo "@@@ accroche"; git show "$r:mesures/accroche_ig.csv" 2>/dev/null | sed -n '1p'; git show "$r:mesures/accroche_ig.csv" 2>/dev/null | tail -300
echo; echo "@@@ references"; git show "$r:mesures/stats_reels.csv" 2>/dev/null | sed -n '1p'; git show "$r:mesures/stats_reels.csv" 2>/dev/null | grep -E '^[^,]*,(en_ep44_jumpstart|en_ep46_garagewarmup),instagram,'
echo; echo "@@@ echeances"
C="$HOME/.config/shorts-factory"
[ -f "$C/instagram_token.json" ] && echo "instagram $(grep -o '"renouvele": *"[^"]*' "$C/instagram_token.json" | cut -d'"' -f4)"
[ -f "$C/youtube_audit_envoye" ] && echo "audit $(head -1 "$C/youtube_audit_envoye")"
L="$HOME/Library/Logs/underthehood-instagram.log"
[ -f "$L" ] && echo "uploadpost $(grep -o 'last_reset":"[^"]*' "$L" | tail -1 | cut -d'"' -f3)"
echo; echo "@@@ abonnes"; git show "$r:mesures/abonnes.csv" 2>/dev/null | sed -n '1p'; git show "$r:mesures/abonnes.csv" 2>/dev/null | tail -200
echo; echo "@@@ tournee"
L="$HOME/Library/Logs/underthehood-instagram.log"
if [ -f "$L" ]; then
  n=$(grep -n '^== tournée' "$L" | tail -1 | cut -d: -f1)
  if [ -n "$n" ]; then
    bloc=$(tail -n +"$n" "$L")
    echo "derniere $(printf '%s\n' "$bloc" | head -1 | sed 's/^== tournée //')"
    echo "tracebacks $(printf '%s\n' "$bloc" | grep -c Traceback)"
    printf '%s\n' "$bloc" | grep -q 'synchro impossible' && echo "synchro bloquee"
    printf '%s\n' "$bloc" | grep -q 'push refusé' && echo "push refuse"
    printf '%s\n' "$bloc" | grep -q 'monthly_limit_reached' && echo "uploadpost epuise"
    printf '%s\n' "$bloc" | grep -E 'raté de|BLOQUÉ' | sed 's/^/alerte /'
  fi
fi
echo "ecart $(git rev-list --left-right --count HEAD...$r 2>/dev/null)"
C="$HOME/.config/shorts-factory"
if [ -f "$C/youtube_api_audite" ]; then echo "ytapi allumee"; elif [ -f "$C/youtube_token.json" ]; then echo "ytapi attente"; else echo "ytapi sansjeton"; fi
echo; echo "@@@ journal"; [ -f "$j" ] && grep -E '^(## |- 20[0-9][0-9]-)' "$j" | tail -3
exit 0
`

const LIBELLES: Record<string, string> = {
  script: 'texte',
  texte_valide: 'découpage / planche',
  voix: 'voix',
  rendu: 'vidéo',
  video_validee: 'programmé',
  programme: 'programmé',
  publie: 'publié',
}
const CACHES = new Set(['abandonne', 'video_refusee', 'retire', 'refuse_h'])

// Heure de Paris sans Intl : UTC+2 du dernier dimanche de mars 01:00Z au dernier dimanche d'octobre 01:00Z.
function dernierDimanche(annee: number, mois: number): number {
  const fin = new Date(Date.UTC(annee, mois + 1, 0, 1))
  return fin.getTime() - fin.getUTCDay() * 86400000
}
function paris(iso: string): string {
  const t = Date.parse(iso)
  if (Number.isNaN(t)) return iso
  const an = new Date(t).getUTCFullYear()
  const ete = t >= dernierDimanche(an, 2) && t < dernierDimanche(an, 9)
  const p = new Date(t + (ete ? 2 : 1) * 3600000)
  const jours = ['dim.', 'lun.', 'mar.', 'mer.', 'jeu.', 'ven.', 'sam.']
  const deux = (n: number) => String(n).padStart(2, '0')
  return `${jours[p.getUTCDay()]} ${deux(p.getUTCDate())}/${deux(p.getUTCMonth() + 1)} ${p.getUTCHours()} h ${deux(p.getUTCMinutes())}`
}

function sections(sortie: string): { nom: string; texte: string }[] {
  return sortie
    .split(/^@@@ /m)
    .filter(Boolean)
    .map(bloc => {
      const fin = bloc.indexOf('\n')
      return { nom: (fin < 0 ? bloc : bloc.slice(0, fin)).trim(), texte: fin < 0 ? '' : bloc.slice(fin + 1) }
    })
}

// en_ep = série principale (« ép. »), en_hn = Reels à part (« hn »), fr_ep = version française (« FR »).
const SERIES: Record<string, string> = { en_ep: 'ép.', en_hn: 'hn', fr_ep: 'FR' }
const ORDRE = ['ép.', 'hn', 'FR']

function episode(chemin: string, json: string, maintenant: number): Episode | null {
  const id = chemin.split('/')[1] ?? chemin
  const m = /^(en|fr)_(ep|hn)(\d+)_(.+)$/.exec(id)
  if (!m) return null
  const serie = SERIES[`${m[1]}_${m[2]}`] ?? `${m[1]}_${m[2]}`
  const numero = Number(m[3])
  const sujet = (m[4] ?? '').replace(/_/g, ' ')
  let s: { etape?: string; publish_at?: string | null }
  try {
    s = JSON.parse(json)
  } catch {
    return { id, serie, numero, sujet, etape: '?', libelle: 'statut.json illisible', publishAt: null }
  }
  const etape = s.etape ?? '?'
  const publishAt = s.publish_at ?? null
  let libelle = LIBELLES[etape] ?? etape
  // video_validee reste l'étape écrite après la publication : le créneau passé dit « publié ».
  if ((etape === 'video_validee' || etape === 'programme') && publishAt && Date.parse(publishAt) <= maintenant) {
    libelle = 'publié'
  }
  return { id, serie, numero, sujet, etape, libelle, publishAt }
}

function table(csv: string): Record<string, string>[] {
  const lignes = csv.trim().split('\n').filter(Boolean)
  const tete = (lignes[0] ?? '').split(',')
  return lignes.slice(1).map(l => {
    const c = l.split(',')
    return Object.fromEntries(tete.map((t, k) => [t, c[k] ?? '']))
  })
}

// Dernier relevé de chaque Reel, les plus récents d'abord (mesures/stats_reels.csv, une ligne par relevé horaire).
function stats(csv: string): string[] {
  const dernier = new Map<string, Record<string, string>>()
  for (const l of table(csv)) {
    if (l.erreur || !l.vues || !l.episode) continue
    const k = `${l.episode}|${l.plateforme}`
    if ((dernier.get(k)?.releve ?? '') <= (l.releve ?? '')) dernier.set(k, l)
  }
  return [...dernier.values()]
    .sort((a, b) => Number(a.heures) - Number(b.heures))
    .slice(0, 6)
    .map(l => {
      const h = Number(l.heures)
      const age = h < 48 ? `${Math.round(h)} h` : `J+${Math.floor(h / 24)}`
      const ep = (l.episode ?? '').replace(/^en_/, '')
      const pl = (n: string | undefined, mot: string) => (n ? `${n} ${mot}${Number(n) > 1 ? 's' : ''}` : '')
      const extra = [pl(l.partages, 'partage'), l.enregistrements && `${l.enregistrements} enreg.`].filter(Boolean).join(', ')
      return `${ep} · ${l.plateforme} ${age} : ${l.vues} vues${extra ? `, ${extra}` : ''}`
    })
}

const PLATEFORMES: Record<string, string> = { instagram: 'Instagram', facebook: 'Facebook', youtube: 'YouTube' }

// Abonnés : dernier relevé par plateforme, et l'écart avec le relevé le plus proche d'il y a 24 h.
function abonnes(csv: string): string[] {
  const par = new Map<string, { t: number; n: number }[]>()
  for (const l of table(csv)) {
    const t = Date.parse(l.releve ?? ''), n = Number(l.abonnes)
    if (l.erreur || Number.isNaN(t) || !l.abonnes || Number.isNaN(n)) continue
    par.set(l.plateforme ?? '?', [...(par.get(l.plateforme ?? '?') ?? []), { t, n }])
  }
  return [...par.entries()].map(([pl, rel]) => {
    rel.sort((a, b) => a.t - b.t)
    const fin = rel[rel.length - 1]!
    const avant = rel.filter(r => r.t <= fin.t - 20 * 3600000).pop()
    const d = avant ? fin.n - avant.n : null
    const ecart = d === null ? '' : ` (${d >= 0 ? '+' : ''}${d} en 24 h)`
    return `${PLATEFORMES[pl] ?? pl} : ${fin.n}${ecart}`
  })
}

// Santé de la tournée du Mac : dernier passage, synchro, clone, quota Upload-Post, audit YouTube ; alertes à part.
function tournee(texte: string, maintenant: number): { lignes: string[]; alertes: string[] } {
  const lignes: string[] = [], alertes: string[] = [], vus = new Set<string>()
  const t = texte.split('\n')
  const val = (cle: string) => t.find(l => l.startsWith(cle + ' '))?.slice(cle.length + 1).trim()
  const der = val('derniere')
  if (der) {
    const min = Math.round((maintenant - Date.parse(der)) / 60000)
    const il = Number.isNaN(min) ? '' : min < 90 ? ` (il y a ${min} min)` : ` (il y a ${Math.round(min / 60)} h)`
    lignes.push(`Dernier passage : ${paris(der)}${il}`)
    if (!Number.isNaN(min) && min > 150) alertes.push('La tournée du Mac ne passe plus (plus de 2 h 30 sans passage).')
  } else lignes.push('Dernier passage : journal de la tournée introuvable')
  if (t.includes('synchro bloquee')) alertes.push('Synchro bloquée : le clone de la tournée ne suit plus main.')
  else if (t.includes('push refuse')) lignes.push('Synchro : push refusé, réessai au passage suivant')
  else if (der) lignes.push('Synchro : OK')
  const ecart = (val('ecart') ?? '').split(/\s+/).map(Number)
  if (ecart.length === 2 && !ecart.some(Number.isNaN))
    lignes.push(ecart[0] || ecart[1] ? `Clone : ${ecart[0]} commit(s) à pousser, ${ecart[1]} en retard` : 'Clone : à jour avec main')
  const tb = Number(val('tracebacks') ?? '0')
  if (tb > 0) alertes.push(`${tb} erreur(s) Python au dernier passage (voir le journal de la tournée).`)
  if (t.includes('uploadpost epuise')) lignes.push('Upload-Post : quota gratuit du mois épuisé (YouTube en attente)')
  const yt = val('ytapi')
  lignes.push(yt === 'allumee' ? 'YouTube : notre API, allumée' : yt === 'attente' ? "YouTube : audit Google en attente (API éteinte)" : 'YouTube : pas de jeton pour notre API')
  for (const l of t.filter(l => l.startsWith('alerte ')).map(l => l.slice(7))) {
    const rate = /^(\S+) : créneau (\S+) raté/.exec(l)
    const bloque = /^episodes\/(\S+) : BLOQUÉ, (.+)$/.exec(l)
    const msg = rate ? `${rate[1]} : créneau du ${paris(rate[2]!)} raté, à reprogrammer` : bloque ? `${bloque[1]} bloqué : ${bloque[2]}` : l
    if (!vus.has(msg)) { vus.add(msg); alertes.push(msg) }
  }
  return { lignes, alertes }
}

// A7-A9 décidés par h le 16/11 vers 16 h : un Reel en fait partie si statut.json le dit (« accents » contient A7)
// ou, à défaut, s'il est publié après la décision.
const DEBUT_A7 = Date.parse('2026-11-16T15:30:00Z')
const REFS: Record<string, string> = { en_ep44_jumpstart: 'la pince', en_ep46_garagewarmup: 'le garage' }

type Releve = { episode: string; heures: number; vues: number; partages: number; commentaires: number }
function releves(csv: string): Releve[] {
  return table(csv)
    .filter(l => l.plateforme === 'instagram' && !l.erreur && l.vues)
    .map(l => ({ episode: l.episode ?? '', heures: Number(l.heures), vues: Number(l.vues), partages: Number(l.partages || 0), commentaires: Number(l.commentaires || 0) }))
}
function dernierParReel(r: Releve[]): Map<string, Releve> {
  const m = new Map<string, Releve>()
  for (const x of r) if ((m.get(x.episode)?.heures ?? -1) <= x.heures) m.set(x.episode, x)
  return m
}
function mediane(xs: number[]): number {
  const t = [...xs].sort((a, b) => a - b)
  return t.length ? (t.length % 2 ? t[(t.length - 1) / 2]! : (t[t.length / 2 - 1]! + t[t.length / 2]!) / 2) : 0
}
const nom = (id: string) => id.replace(/^en_/, '')

// Suivi du test A7-A9 : chaque Reel du bloc contre les critères du règlement (skip < 27 %, partages > 1,5 ‰,
// commentaires ≥ 3 × la médiane des Reels récents).
function testA7(stats: string, accroche: string, eps: { id: string; publishAt: string | null; accents: string }[]): string[] {
  const der = dernierParReel(releves(stats))
  const skip = new Map<string, number>()
  for (const l of table(accroche)) if (l.metrique === 'reels_skip_rate' && l.valeur) skip.set(l.episode ?? '', Number(l.valeur))
  const medCom = mediane([...der.values()].map(r => r.commentaires))
  // « accents » : « A7 », « A7-A9 » ou une plage qui couvre A7 (« A1-A9 »)
  const couvreA7 = (t: string) => /A7/.test(t) || [...t.matchAll(/A(\d+)\s*-\s*A?(\d+)/g)].some(m => Number(m[1]) <= 7 && Number(m[2]) >= 7)
  const bloc = eps.filter(e => couvreA7(e.accents) || (e.publishAt && Date.parse(e.publishAt) >= DEBUT_A7))
  if (bloc.length === 0) return []
  return bloc.map(e => {
    const r = der.get(e.id)
    if (!r) return `${nom(e.id)} : pas encore de relevé Instagram`
    const sk = skip.get(e.id)
    const pm = r.vues ? (r.partages / r.vues) * 1000 : 0
    const ratio = medCom ? r.commentaires / medCom : 0
    const c = (ok: boolean) => (ok ? '✓' : '✗')
    const tSkip = sk === undefined ? 'skip ?' : `skip ${sk} % ${c(sk < 27)}`
    const age = r.heures < 48 ? `${Math.round(r.heures)} h` : `J+${Math.floor(r.heures / 24)}`
    return `${nom(e.id)} (${age}, ${r.vues} vues) · ${tSkip} · partages ${pm.toFixed(1)} ‰ ${c(pm > 1.5)} · commentaires ×${ratio.toFixed(1)} ${c(ratio >= 3)}`
  })
}

// Décollage : le Reel le plus jeune contre la pince et le garage au même âge (relevé le plus proche).
function decollage(stats: string, refs: string): string[] {
  const der = dernierParReel(releves(stats))
  const jeune = [...der.values()].filter(r => !REFS[r.episode]).sort((a, b) => a.heures - b.heures)[0]
  if (!jeune || jeune.heures > 72) return []
  const lignes = [`${nom(jeune.episode)} : ${jeune.vues} vues à ${Math.round(jeune.heures * 10) / 10} h`]
  const hist = releves(refs)
  for (const [id, label] of Object.entries(REFS)) {
    const pts = hist.filter(r => r.episode === id)
    if (!pts.length) continue
    const p = pts.reduce((a, b) => (Math.abs(b.heures - jeune.heures) < Math.abs(a.heures - jeune.heures) ? b : a))
    if (Math.abs(p.heures - jeune.heures) > Math.max(1, jeune.heures * 0.25)) continue
    const sens = jeune.vues >= p.vues ? 'au-dessus' : 'en dessous'
    lignes.push(`${label} en avait ${p.vues} à ${Math.round(p.heures * 10) / 10} h → ${sens}`)
  }
  return lignes
}

// Échéances : jeton Instagram (60 jours après « renouvele »), audit YouTube (jours écoulés), quota Upload-Post (mensuel).
function echeances(texte: string, maintenant: number): string[] {
  const val = (cle: string) => texte.split('\n').find(l => l.startsWith(cle + ' '))?.slice(cle.length + 1).trim()
  const jours = (t: number) => Math.round((t - maintenant) / 86400000)
  const out: string[] = []
  const ig = Date.parse(val('instagram') ?? '')
  if (!Number.isNaN(ig)) {
    const fin = ig + 60 * 86400000, j = jours(fin)
    out.push(`${j <= 10 ? '⚠ ' : ''}Jeton Instagram : expire le ${paris(new Date(fin).toISOString()).replace(/ \d+ h \d+$/, '')} (dans ${j} j)`)
  }
  const au = Date.parse(val('audit') ?? '')
  if (!Number.isNaN(au)) {
    const n = Math.floor((maintenant - au) / 86400000)   // date du jour (minuit UTC) : 0 = aujourd'hui
    out.push(`Audit YouTube : envoyé ${n <= 0 ? "aujourd'hui" : `il y a ${n} j`}, réponse attendue par mail`)
  }
  const up = Date.parse((val('uploadpost') ?? '') + (/(Z|[+-]\d\d:?\d\d)$/.test(val('uploadpost') ?? '') ? '' : 'Z'))
  if (!Number.isNaN(up)) {
    const d = new Date(up)
    let suiv = Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate(), d.getUTCHours())
    while (suiv < maintenant) { const n = new Date(suiv); suiv = Date.UTC(n.getUTCFullYear(), n.getUTCMonth() + 1, n.getUTCDate(), n.getUTCHours()) }
    out.push(`Upload-Post : quota remis à zéro le ${paris(new Date(suiv).toISOString()).replace(/ \d+ h \d+$/, '')} (dans ${jours(suiv)} j)`)
  }
  return out
}

async function collecter($: EngineInterface, depot: string, journal: string): Promise<Vue> {
  const maintenant = await $.clock.now()
  const vide: Vue = { luA: maintenant, depot, dernierCommit: '', erreur: null, episodes: [], attente: [], stats: [], abonnes: [], tournee: [], alertes: [], testA7: [], decollage: [], echeances: [], journal: [] }
  let sortie = ''
  try {
    const r = await $.process.run(['sh', '-c', COLLECTE, 'sh', depot, journal], { timeoutMs: 20000 })
    sortie = r.stdout
  } catch (err) {
    return { ...vide, erreur: `lecture impossible : ${String(err)}` }
  }
  const v = { ...vide }
  const brut: Record<string, string> = {}
  const accents: { id: string; publishAt: string | null; accents: string }[] = []
  for (const { nom, texte } of sections(sortie)) {
    if (['stats', 'accroche', 'references', 'echeances'].includes(nom)) brut[nom] = texte
    if (nom.startsWith('statut ')) {
      try {
        const j = JSON.parse(texte) as { accents?: unknown; publish_at?: string | null; etape?: string }
        const id = nom.slice(7).split('/')[1] ?? ''
        if (j.etape !== 'abandonne') accents.push({ id, publishAt: j.publish_at ?? null, accents: String(j.accents ?? '') })
      } catch {}
    }
    if (nom === 'erreur') v.erreur = texte.trim()
    else if (nom === 'depot') v.depot = texte.trim()
    else if (nom === 'commit') v.dernierCommit = texte.trim()
    else if (nom.startsWith('statut ')) {
      const ep = episode(nom.slice(7), texte, maintenant)
      if (ep && !CACHES.has(ep.etape)) v.episodes.push(ep)
    } else if (nom === 'attente')
      v.attente = texte.split('\n').filter(l => /^\s*[-*] /.test(l)).map(l => l.replace(/^\s*[-*] /, '').trim())
    else if (nom === 'stats') v.stats = stats(texte)
    else if (nom === 'abonnes') v.abonnes = abonnes(texte)
    else if (nom === 'tournee') ({ lignes: v.tournee, alertes: v.alertes } = tournee(texte, maintenant))
    else if (nom === 'journal') v.journal = texte.split('\n').filter(Boolean).map(l => l.replace(/^(## |- )/, '').slice(0, 120)).reverse()
  }
  v.testA7 = testA7(brut.stats ?? '', brut.accroche ?? '', accents.filter(a => a.publishAt && Date.parse(a.publishAt) <= maintenant))
  v.decollage = decollage(brut.stats ?? '', brut.references ?? '')
  v.echeances = echeances(brut.echeances ?? '', maintenant)
  v.episodes.sort((a, b) => ORDRE.indexOf(a.serie) - ORDRE.indexOf(b.serie) || a.numero - b.numero || a.id.localeCompare(b.id))
  return v
}

// Le même tableau en texte, pour /vue : il s'affiche dans la conversation même quand l'app ne montre pas le panneau.
function resume(v: Vue): string {
  if (v.erreur) return `Vue d'ensemble : ${v.erreur}`
  const bloc = (titre: string, lignes: string[]) => (lignes.length ? [`**${titre}**`, ...lignes.map(l => `- ${l}`), ''] : [])
  const enCours = v.episodes.filter(ep => ep.libelle !== 'publié' && ep.libelle !== 'programmé').map(ep => `${ep.serie} ${ep.numero} ${ep.sujet} · ${ep.libelle}`)
  const prog = v.episodes
    .filter(ep => ep.publishAt && Date.parse(ep.publishAt) > v.luA)
    .sort((a, b) => Date.parse(a.publishAt!) - Date.parse(b.publishAt!))
    .map(ep => `${ep.serie} ${ep.numero} ${ep.sujet} · ${paris(ep.publishAt!)}`)
  return [
    ...bloc('À surveiller', v.alertes.map(a => `⚠ ${a}`)),
    ...bloc('Test A7-A9', v.testA7.length ? v.testA7 : ['pas encore de Reel A7-A9 publié']),
    ...bloc('Décollage du dernier Reel', v.decollage),
    ...bloc('Derniers Reels', v.stats),
    ...bloc('Abonnés', v.abonnes),
    ...bloc('En cours', enCours),
    ...bloc('Prochaines publications (Paris)', prog),
    ...bloc('Tournée du Mac', [...v.tournee, ...v.echeances]),
    ...bloc('Attend h', v.attente.slice(0, 6)),
    `_main du ${v.dernierCommit ? paris(v.dernierCommit) : '?'}, lu ${paris(new Date(v.luA).toISOString())}_`,
  ].join('\n')
}

async function rafraichir($: EngineInterface, depot: string, journal: string): Promise<void> {
  const v = await collecter($, depot, journal)
  await update($, vue, () => v)
}

export const register: Register = (on, options) => {
  const depot = String(options.depot ?? '')
  const journal = String(options.journal ?? '/mnt/project-files/journal.md')
  let arret: { cancel: () => void } | null = null

  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'vue', description: "Ouvrir la vue d'ensemble Under the Hood" })
    void $.ui.open({ id: PANE, title: TITRE })
    void rafraichir($, depot, journal)
    arret?.cancel()
    arret = $.clock.every(5 * 60 * 1000, () => void rafraichir($, depot, journal))
    return next(e)
  })

  on('command.run', { command: 'vue' }, async $ => {
    const v = await collecter($, depot, journal)
    await update($, vue, () => v)
    const r = await $.ui.open({ id: PANE, title: TITRE })
    const ou = r.isPlaced ? '' : `\n\n_(panneau latéral non affiché par cette app${'reason' in r ? ` : ${String(r.reason)}` : ''})_`
    return { text: resume(v) + ou }
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button } = $.ui.resolve(e)
    const v = await read($, vue)
    const actualiser = <Button key="actualiser" label="Actualiser" onPress={() => rafraichir($, depot, journal)} />

    if (!v) return <Box flexDirection="column"><Text dimColor>Lecture de main…</Text></Box>
    if (v.erreur)
      return (
        <Box flexDirection="column">
          <Text color={ORANGE}>{v.erreur}</Text>
          <Text dimColor>Réglage « depot » du mod : chemin du clone shorts-factory.</Text>
          {actualiser}
        </Box>
      )

    const maintenant = v.luA
    const enCours = v.episodes.filter(ep => ep.libelle !== 'publié' && ep.libelle !== 'programmé')
    const programmes = v.episodes
      .filter(ep => ep.publishAt && Date.parse(ep.publishAt) > maintenant)
      .sort((a, b) => Date.parse(a.publishAt!) - Date.parse(b.publishAt!))
    const publies = v.episodes
      .filter(ep => ep.libelle === 'publié')
      .sort((a, b) => Date.parse(a.publishAt ?? '') - Date.parse(b.publishAt ?? ''))
      .slice(-3)
      .reverse()
    const titre = (t: string) => <Text bold color={ORANGE}>{t}</Text>
    const ligne = (ep: Episode, detail: string) => (
      <Text>
        <Text bold color={CREME}>{ep.serie} {ep.numero}</Text> {ep.sujet} <Text dimColor>· {detail}</Text>
      </Text>
    )

    return (
      <Box flexDirection="column" gap={1}>
        {v.alertes.length > 0 && (
          <Box flexDirection="column">
            {titre('À surveiller')}
            {v.alertes.map(a => <Text color={ORANGE}>⚠ {a}</Text>)}
          </Box>
        )}
        <Box flexDirection="column">
          {titre('Attend h')}
          {v.attente.length === 0 && <Text dimColor>Rien (episodes/A_FAIRE_H.md vide).</Text>}
          {v.attente.slice(0, 6).map(a => <Text>• {a}</Text>)}
        </Box>
        <Box flexDirection="column">
          {titre('En cours')}
          {enCours.length === 0 && <Text dimColor>Aucun épisode en production.</Text>}
          {enCours.map(ep => ligne(ep, ep.libelle))}
        </Box>
        <Box flexDirection="column">
          {titre('Prochaines publications (Paris)')}
          {programmes.length === 0 && <Text dimColor>Rien de programmé.</Text>}
          {programmes.map(ep => ligne(ep, paris(ep.publishAt!)))}
        </Box>
        <Box flexDirection="column">
          {titre('Derniers publiés')}
          {publies.map(ep => ligne(ep, ep.publishAt ? paris(ep.publishAt) : 'publié'))}
        </Box>
        <Box flexDirection="column">
          {titre('Derniers Reels')}
          {v.stats.length === 0 && <Text dimColor>Aucun relevé dans mesures/stats_reels.csv.</Text>}
          {v.stats.map(s => <Text>{s}</Text>)}
        </Box>
        <Box flexDirection="column">
          {titre('Test A7-A9 (accroche débat, chute, question)')}
          {v.testA7.length === 0 && <Text dimColor>Pas encore de Reel A7-A9 publié.</Text>}
          {v.testA7.map(t => <Text>{t}</Text>)}
        </Box>
        {v.decollage.length > 0 && (
          <Box flexDirection="column">
            {titre('Décollage du dernier Reel')}
            {v.decollage.map((t, k) => (k === 0 ? <Text>{t}</Text> : <Text dimColor>{t}</Text>))}
          </Box>
        )}
        <Box flexDirection="column">
          {titre('Abonnés')}
          {v.abonnes.length === 0 && <Text dimColor>Aucun relevé dans mesures/abonnes.csv.</Text>}
          {v.abonnes.map(a => <Text>{a}</Text>)}
        </Box>
        <Box flexDirection="column">
          {titre('Tournée du Mac')}
          {v.tournee.map(l => <Text dimColor>{l}</Text>)}
          {v.echeances.map(l => (l.startsWith('⚠') ? <Text color={ORANGE}>{l}</Text> : <Text dimColor>{l}</Text>))}
        </Box>
        {v.journal.length > 0 && (
          <Box flexDirection="column">
            {titre('Journal')}
            {v.journal.map(j => <Text dimColor>{j}</Text>)}
          </Box>
        )}
        <Box flexDirection="column">
          <Text dimColor>
            main du {v.dernierCommit ? paris(v.dernierCommit) : '?'} · lu {paris(new Date(v.luA).toISOString())}
          </Text>
          {actualiser}
        </Box>
      </Box>
    )
  })

  on('session.end', async ($, e, next) => {
    arret?.cancel()
    arret = null
    return next(e)
  })
}
