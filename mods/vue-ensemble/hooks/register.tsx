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
const vue = atom({ plugin: 'vue-ensemble', key: 'vue' } as const, null, { shape: 'vue-2' })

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

async function collecter($: EngineInterface, depot: string, journal: string): Promise<Vue> {
  const maintenant = await $.clock.now()
  const vide: Vue = { luA: maintenant, depot, dernierCommit: '', erreur: null, episodes: [], attente: [], stats: [], abonnes: [], tournee: [], alertes: [], journal: [] }
  let sortie = ''
  try {
    const r = await $.process.run(['sh', '-c', COLLECTE, 'sh', depot, journal], { timeoutMs: 20000 })
    sortie = r.stdout
  } catch (err) {
    return { ...vide, erreur: `lecture impossible : ${String(err)}` }
  }
  const v = { ...vide }
  for (const { nom, texte } of sections(sortie)) {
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
  v.episodes.sort((a, b) => ORDRE.indexOf(a.serie) - ORDRE.indexOf(b.serie) || a.numero - b.numero || a.id.localeCompare(b.id))
  return v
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
    await rafraichir($, depot, journal)
    await $.ui.open({ id: PANE, title: TITRE })
    return { text: "Vue d'ensemble ouverte." }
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
          {titre('Abonnés')}
          {v.abonnes.length === 0 && <Text dimColor>Aucun relevé dans mesures/abonnes.csv.</Text>}
          {v.abonnes.map(a => <Text>{a}</Text>)}
        </Box>
        <Box flexDirection="column">
          {titre('Tournée du Mac')}
          {v.tournee.map(l => <Text dimColor>{l}</Text>)}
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
