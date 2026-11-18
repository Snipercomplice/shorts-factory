export type Fil = {
  id: string
  titre: string
  etat: string
  derniere: string
  resolu: boolean
  attend: string
  tokens: number
  contexte: number
}

export type Tableau = {
  fils: Fil[]
  majA: string
  erreur: string
}

declare module 'claude-code' {
  interface PluginState {
    'fils-du-projet': { tableau: Shaped<Tableau> }
  }
}
