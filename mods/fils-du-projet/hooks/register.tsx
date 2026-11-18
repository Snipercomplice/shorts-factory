// Panneau « Fils du projet » : les fils de ce projet Claude, leur état, leur
// dernière activité (heure de Bruxelles) et, pour ceux qui attendent h, la
// première phrase de leur dernier message.
//
// Source : l'outil du projet `mcp__hearthbot__list_threads` (titre, état,
// dernière activité) et `mcp__hearthbot__read_thread` (dernier message d'un
// fil qui attend). Il n'existe que dans une session de projet : ailleurs, le
// panneau le dit au lieu d'inventer.
//
// Usage : chargé, il ouvre le panneau ; /fils le rouvre ; « Rafraîchir » ou
// toutes les 2 minutes.
import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Fil, Tableau } from '../types'

const PANE = 'fils-du-projet'
const TITRE = 'Fils du projet'
const TOUTES_LES = 2 * 60 * 1000
const FENETRE_H = 24 // fils actifs dans les dernières 24 h
const FINIS_H = 6 // fils finis gardés 6 h

const VIDE: Tableau = { fils: [], majA: '', erreur: '' }
const tableau = atom({ plugin: 'fils-du-projet', key: 'tableau' } as const, VIDE, {
  shape: 'tableau-2',
})

// Fiche déjà lue, par fil et par activité : on ne relit que ce qui a bougé.
type Fiche = { attend: string; tokens: number; contexte: number; limite?: Record<string, unknown> }
const fiches = new Map<string, Fiche>()

type Brut = {
  thread_id?: string
  session_id?: string
  title?: string
  state?: string
  last_activity_at?: string
  resolved?: boolean
}

function texteDe(v: unknown): string {
  if (typeof v === 'string') return v
  if (Array.isArray(v)) return v.map(texteDe).join('\n')
  if (v && typeof v === 'object') {
    const o = v as Record<string, unknown>
    if (typeof o.text === 'string') return o.text
    if ('content' in o) return texteDe(o.content)
    if ('result' in o) return texteDe(o.result)
  }
  return ''
}

function jsonDe(v: unknown): Record<string, unknown> | undefined {
  const s = texteDe(v)
  const debut = s.indexOf('{"')
  const fin = s.lastIndexOf('}')
  if (debut < 0 || fin <= debut) return undefined
  try {
    return JSON.parse(s.slice(debut, fin + 1)) as Record<string, unknown>
  } catch {
    return undefined
  }
}

// Appel d'un outil MCP du projet ; son type précis n'existe qu'une fois les outils connectés.
async function appel($: EngineInterface, tool: string, args: object): Promise<unknown> {
  return $.tool.call({ tool, ...args } as Parameters<EngineInterface['tool']['call']>[0])
}

function premierePhrase(corps: string): string {
  const net = corps
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[*_`#>]/g, '')
    .replace(/\s+/g, ' ')
    .trim()
  const m = net.match(/^(.+?[.!?])(\s|$)/)
  const phrase = (m?.[1] ?? net).trim()
  return phrase.length > 150 ? phrase.slice(0, 147) + '…' : phrase
}

async function lireAttente($: EngineInterface, id: string): Promise<string> {
  const r = await appel($, 'mcp__hearthbot__read_thread', {
    thread_id: id,
    limit: 4,
    order: 'newest_first',
  })
  const j = jsonDe(r)
  const msgs = (j?.messages ?? []) as { author?: string; body?: string }[]
  const dernier = msgs.find(m => m.author === 'agent' && m.body)
  return dernier?.body ? premierePhrase(dernier.body) : ''
}

// Fiche de la session du fil : « ce qu'il attend » (post_turn_summary.needs_action),
// tokens consommés, contexte rempli, limite d'usage du compte.
async function ficheSession($: EngineInterface, cse: string): Promise<Fiche> {
  const vide: Fiche = { attend: '', tokens: 0, contexte: 0 }
  if (!cse) return vide
  const r = await appel($, 'mcp__claude-code-remote__get_session', {
    session_id: cse.replace(/^cse_/, 'session_'),
  })
  type Ccr = {
    post_turn_summary?: Record<string, string>
    external_metadata?: {
      usage?: Record<string, number>
      context_usage?: { max_tokens?: number; used_tokens?: number }
      rate_limit_info?: Record<string, unknown>
    }
  }
  const c = (jsonDe(r) as { ccr?: Ccr } | undefined)?.ccr
  if (!c) return vide
  const p = c.post_turn_summary ?? {}
  const u = c.external_metadata?.usage ?? {}
  const cu = c.external_metadata?.context_usage ?? {}
  const tokens = ['input_tokens', 'output_tokens', 'cache_read_tokens', 'cache_write_tokens'].reduce(
    (n, k) => n + (typeof u[k] === 'number' ? u[k]! : 0),
    0,
  )
  return {
    attend: p.needs_action || p.status_detail || '',
    tokens,
    contexte: cu.max_tokens ? Math.round((100 * (cu.used_tokens ?? 0)) / cu.max_tokens) : 0,
    limite: c.external_metadata?.rate_limit_info,
  }
}

// La page « Fils du projet » (artefact) lit ce document : le panneau ne s'affiche pas
// dans les fils de projet de l'app, la page si.
const PAGE = 'https://claude.ai/artifact/CCaKqC1GCuirasgNH5wKfu'
let versionPage: number | undefined
async function versLaPage($: EngineInterface, fils: Fil[], majA: string, limite: Record<string, unknown> | null) {
  const ecrire = (v: number | undefined) =>
    appel($, 'ArtifactData', {
      action: 'set',
      url: PAGE,
      collection: 'fils',
      doc_id: 'etat',
      data: { majA, fils, limite },
      ...(v ? { if_version: v } : {}),
    })
  const lireVersion = async () => {
    const g = texteDe(await appel($, 'ArtifactData', { action: 'get', url: PAGE, collection: 'fils', doc_id: 'etat' }))
    const m = g.match(/"version"\s*:\s*(\d+)/) ?? g.match(/version\D{0,3}(\d+)/i)
    return m ? Number(m[1]) : undefined
  }
  if (versionPage === undefined) versionPage = await lireVersion()
  let t = texteDe(await ecrire(versionPage))
  let m = t.match(/version\D{0,3}(\d+)/i)
  if (!/set "fils"\/"etat"|committed|written|\(version/i.test(t)) {
    versionPage = await lireVersion()
    t = texteDe(await ecrire(versionPage))
    m = t.match(/version\D{0,3}(\d+)/i)
  }
  versionPage = m ? Number(m[1]) : undefined
}

async function rafraichir($: EngineInterface) {
  const maintenant = await $.clock.now()
  const depuis = new Date(maintenant - FENETRE_H * 3600e3).toISOString()
  try {
    const r = await appel($, 'mcp__hearthbot__list_threads', { since: depuis, limit: 50 })
    const j = jsonDe(r)
    if (!j) throw new Error('réponse illisible')
    const bruts = ((j.sessions ?? j.threads ?? []) as Brut[]).filter(b => b.thread_id)
    const fils: Fil[] = []
    let limite: Record<string, unknown> | null = null
    let plusRecente = ''
    for (const b of bruts) {
      const derniere = b.last_activity_at ?? ''
      const age = maintenant - Date.parse(derniere)
      if (b.state === 'done' && age > FINIS_H * 3600e3) continue
      const cle = `${b.thread_id}@${derniere}`
      if (!fiches.has(cle)) {
        let f: Fiche = { attend: '', tokens: 0, contexte: 0 }
        try {
          f = await ficheSession($, b.session_id ?? '')
        } catch {}
        if (!f.attend && (b.state === 'blocked' || b.state === 'review_ready')) {
          try {
            f.attend = await lireAttente($, b.thread_id!)
          } catch {}
        }
        fiches.set(cle, f)
      }
      const fiche = fiches.get(cle)!
      if (fiche.limite && (!plusRecente || derniere > plusRecente)) {
        plusRecente = derniere
        limite = fiche.limite
      }
      const attend = b.state === 'done' ? '' : fiche.attend
      fils.push({
        id: b.thread_id!,
        titre: b.title ?? '(sans titre)',
        etat: b.state ?? '?',
        derniere,
        resolu: b.resolved === true,
        attend,
        tokens: fiche.tokens,
        contexte: fiche.contexte,
      })
    }
    await update($, tableau, () => ({
      fils,
      majA: new Date(maintenant).toISOString(),
      erreur: '',
    }))
    await versLaPage($, fils, new Date(maintenant).toISOString(), limite).catch(() => {
      versionPage = undefined
    })
  } catch (err) {
    const msg = String((err as Error)?.message ?? err)
    await update($, tableau, t => ({
      ...t,
      majA: new Date(maintenant).toISOString(),
      erreur: `Lecture impossible (${msg}). Ce panneau ne marche que dans un fil du projet, où Claude a la liste des fils.`,
    }))
  }
}

let fmtHeure: Intl.DateTimeFormat | undefined
let fmtJour: Intl.DateTimeFormat | undefined
function heure(iso: string, maintenant: number): string {
  const d = new Date(iso)
  if (Number.isNaN(d.getTime())) return '?'
  fmtHeure ??= new Intl.DateTimeFormat('fr-BE', {
    timeZone: 'Europe/Brussels',
    hour: '2-digit',
    minute: '2-digit',
  })
  fmtJour ??= new Intl.DateTimeFormat('fr-BE', { timeZone: 'Europe/Brussels', day: '2-digit', month: '2-digit' })
  const h = fmtHeure.format(d)
  const memeJour = fmtJour.format(d) === fmtJour.format(new Date(maintenant))
  const min = Math.floor((maintenant - d.getTime()) / 60000)
  const ilya = min < 1 ? "à l'instant" : min < 60 ? `il y a ${min} min` : `il y a ${Math.floor(min / 60)} h ${String(min % 60).padStart(2, '0')}`
  return `${memeJour ? '' : fmtJour.format(d) + ' '}${h} · ${ilya}`
}

const SECTIONS: { etat: string[]; nom: string; couleur?: string }[] = [
  { etat: ['blocked'], nom: 'Attend h', couleur: '#FF6B1A' },
  { etat: ['review_ready'], nom: 'Prêt à revoir', couleur: '#E0B000' },
  { etat: ['working'], nom: 'En cours', couleur: '#3FA7FF' },
  { etat: ['failed', 'stopped'], nom: 'Arrêté ou en échec' },
  { etat: ['done'], nom: 'Fini (6 dernières heures)' },
]

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'fils', description: 'Ouvrir le tableau des fils du projet' })
    void $.ui.open({ id: PANE, title: TITRE })
    void rafraichir($)
    $.clock.every(TOUTES_LES, () => void rafraichir($))
    return next(e)
  })

  on('command.run', { command: 'fils' }, async $ => {
    await $.ui.open({ id: PANE, title: TITRE })
    void rafraichir($)
    return { text: 'Tableau des fils ouvert.' }
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button } = $.ui.resolve(e)
    const t = await read($, tableau)
    const maintenant = await $.clock.now()
    const vus = new Set<string>()

    return (
      <Box flexDirection="column" gap={1}>
        <Box flexDirection="row" justifyContent="space-between" alignItems="center">
          <Text dimColor>
            {t.majA ? `Mis à jour ${heure(t.majA, maintenant).split(' · ')[0]}` : 'Lecture en cours…'}
          </Text>
          <Button key="rafraichir" onPress={() => void rafraichir($)}>
            Rafraîchir
          </Button>
        </Box>
        {t.erreur !== '' && <Text color="#FF6B1A">{t.erreur}</Text>}
        {t.majA !== '' && t.erreur === '' && t.fils.length === 0 && (
          <Text dimColor>Aucun fil actif ces dernières 24 h.</Text>
        )}
        {SECTIONS.map(s => {
          const liste = t.fils.filter(f => s.etat.includes(f.etat))
          liste.forEach(f => vus.add(f.id))
          if (liste.length === 0) return null
          return (
            <Box key={s.nom} flexDirection="column">
              <Text bold color={s.couleur}>
                {s.nom} ({liste.length})
              </Text>
              {liste.map(f => (
                <Box key={f.id} flexDirection="column" paddingLeft={1} marginTop={1}>
                  <Text bold={!f.resolu} dimColor={f.resolu}>
                    {f.titre}
                  </Text>
                  <Text dimColor>{heure(f.derniere, maintenant)}</Text>
                  {f.attend !== '' && (
                    <Text wrap="wrap" maxLines={3}>
                      Attend : {f.attend}
                    </Text>
                  )}
                </Box>
              ))}
            </Box>
          )
        })}
        {t.fils.filter(f => !vus.has(f.id)).length > 0 && (
          <Text dimColor>
            Autres états : {t.fils.filter(f => !vus.has(f.id)).map(f => `${f.titre} (${f.etat})`).join(', ')}
          </Text>
        )}
        <Text dimColor size="footnote">
          Fils actifs ces 24 dernières heures. « Attend » = première phrase du dernier message de Claude dans le fil.
        </Text>
      </Box>
    )
  })
}
