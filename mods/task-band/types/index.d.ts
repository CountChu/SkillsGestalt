export type Section = { name: string | null; error: string | null }

/** A task the footer of a reply worked on: its number, its title, and how many more it worked on. */
export type CurrentTask = { n: string; title: string; more: number }

/** A task's title and status icon, as table 3 of the task summary gives them. */
export type KnownTask = { title: string; icon: string }

/** What the last footer said: no footer yet, none, or a task. */
export type TaskState = { kind: 'unset' } | { kind: 'none' } | ({ kind: 'task' } & CurrentTask)

declare module 'claude-code' {
  interface PluginState {
    'task-band': {
      section: Section
      sessionTitle: string | null
      task: TaskState
      known: Record<string, KnownTask>
    }
  }
}
