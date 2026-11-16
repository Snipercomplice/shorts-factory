export type Episode = {
  id: string
  serie: string
  numero: number
  sujet: string
  etape: string
  libelle: string
  publishAt: string | null
}

export type Vue = {
  luA: number
  depot: string
  dernierCommit: string
  erreur: string | null
  episodes: Episode[]
  attente: string[]
  stats: string[]
  abonnes: string[]
  tournee: string[]
  alertes: string[]
  testA7: string[]
  decollage: string[]
  echeances: string[]
  journal: string[]
}

declare module 'claude-code' {
  interface PluginState {
    'vue-ensemble': { vue: Shaped<Vue | null> }
  }
}
