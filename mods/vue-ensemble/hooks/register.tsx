// Vue d'ensemble Under the Hood : un panneau à côté du chat qui relit main toutes les 5 min.
// Sources (dans le clone local de shorts-factory, lues sur origin/main sans fetch, la tournée du Mac s'en charge) :
//   episodes/<id>/statut.json    étape et créneau de chaque épisode
//   episodes/A_FAIRE_H.md        ce qui attend h (une puce par ligne, tenu par les fils)
//   production/suivi_shorts.csv  stats relevées
//   journal.md (option)          dernières entrées
import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Episode, Vue } from '../types'

const PANE = 'vue-ensemble'
const TITRE = 'Under the Hood'
const vue = atom({ plugin: 'vue-ensemble', key: 'vue' } as const, null, { shape: 'vue-1' })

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
for f in $(git ls-tree -r --name-only $r episodes | grep '^episodes/en_ep[0-9]*_[^/]*/statut.json$'); do
  echo; echo "@@@ statut $f"; git show "$r:$f"
done
echo; echo "@@@ attente"; git show "$r:episodes/A_FAIRE_H.md" 2>/dev/null
echo; echo "@@@ stats"; git show "$r:production/suivi_shorts.csv" 2>/dev/null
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
const CACHES = new Set(['abandonne', 'video_refusee'])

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

function episode(chemin: string, json: string, maintenant: number): Episode | null {
  const id = chemin.split('/')[1] ?? chemin
  const m = /^en_ep(\d+)_(.+)$/.exec(id)
  if (!m) return null
  const sujet = (m[2] ?? '').replace(/_/g, ' ')
  let s: { etape?: string; publish_at?: string | null }
  try {
    s = JSON.parse(json)
  } catch {
    return { id, numero: Number(m[1]), sujet, etape: '?', libelle: 'statut.json illisible', publishAt: null }
  }
  const etape = s.etape ?? '?'
  const publishAt = s.publish_at ?? null
  let libelle = LIBELLES[etape] ?? etape
  // video_validee reste l'étape écrite après la publication : le créneau passé dit « publié ».
  if ((etape === 'video_validee' || etape === 'programme') && publishAt && Date.parse(publishAt) <= maintenant) {
    libelle = 'publié'
  }
  return { id, numero: Number(m[1]), sujet, etape, libelle, publishAt }
}

function stats(csv: string): string[] {
  const lignes = csv.trim().split('\n').filter(Boolean)
  if (lignes.length < 2) return []
  const tete = (lignes[0] ?? '').split(',')
  const col = (nom: string) => tete.indexOf(nom)
  return lignes
    .slice(1)
    .map(l => l.split(','))
    .sort((a, b) => (a[col('date_publication')] ?? '').localeCompare(b[col('date_publication')] ?? ''))
    .slice(-5)
    .reverse()
    .map(c => {
      const ep = c[col('episode')]?.replace(/^en_/, '') ?? '?'
      const vues = c[col('vues')] || '—'
      const pct = c[col('pct_regarde')] ? `, ${c[col('pct_regarde')]} % regardé` : ''
      const partages = c[col('partages')] ? `, ${c[col('partages')]} partages` : ''
      return `${ep} · ${c[col('plateforme')] ?? ''} ${c[col('jour')] ?? ''} : ${vues} vues${pct}${partages}`
    })
}

async function collecter($: EngineInterface, depot: string, journal: string): Promise<Vue> {
  const maintenant = await $.clock.now()
  const vide: Vue = { luA: maintenant, depot, dernierCommit: '', erreur: null, episodes: [], attente: [], stats: [], journal: [] }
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
    else if (nom === 'journal') v.journal = texte.split('\n').filter(Boolean).map(l => l.replace(/^(## |- )/, '').slice(0, 120)).reverse()
  }
  v.episodes.sort((a, b) => a.numero - b.numero || a.id.localeCompare(b.id))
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
    const publies = v.episodes.filter(ep => ep.libelle === 'publié').slice(-3).reverse()
    const titre = (t: string) => <Text bold color={ORANGE}>{t}</Text>
    const ligne = (ep: Episode, detail: string) => (
      <Text>
        <Text bold color={CREME}>ép. {ep.numero}</Text> {ep.sujet} <Text dimColor>· {detail}</Text>
      </Text>
    )

    return (
      <Box flexDirection="column" gap={1}>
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
          {titre('Stats relevées')}
          {v.stats.length === 0 && <Text dimColor>Aucun relevé dans production/suivi_shorts.csv.</Text>}
          {v.stats.map(s => <Text>{s}</Text>)}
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
