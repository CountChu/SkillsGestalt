export type Section = { name: string | null; error: string | null }

/** What a footer line names: a task, `Task N`, or a spike, `Spike {yymmdd}.{N}`. */
export type Item = 'Task' | 'Spike'

/**
 * A task or spike the footer of a reply worked on: what it is, its number, its title,
 * and how many more it worked on. A value stored before spikes has no `item`: it is a task.
 */
export type CurrentTask = { item?: Item; n: string; title: string; more: number }

/** A title and an icon: a task's from table 3 of the task summary, a spike's from its heading, with 🧪. */
export type KnownTask = { title: string; icon: string }

/** What the last footer said: no footer yet, none, or a task. */
export type TaskState = { kind: 'unset' } | { kind: 'none' } | ({ kind: 'task' } & CurrentTask)

declare module 'claude-code' {
  interface PluginState {
    'task-band': {
      section: Section
      sessionTitle: string | null
      task: TaskState
      /** A task by its bare number, a spike as `Spike {yymmdd}.{N}`. */
      known: Record<string, KnownTask>
    }
  }
}
