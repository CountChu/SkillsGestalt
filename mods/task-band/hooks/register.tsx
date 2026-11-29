import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { CurrentTask, KnownTask, Section, TaskState } from '../types'

const section = atom({ plugin: 'task-band', key: 'section' } as const, { name: null, error: null } as Section)
const sessionTitle = atom({ plugin: 'task-band', key: 'sessionTitle' } as const, null as string | null)
const task = atom({ plugin: 'task-band', key: 'task' } as const, { kind: 'unset' } as TaskState)

const POLL_MS = 30_000
const FOOTER = '📌 **對應 task**：'
const ONLY_NAMED = '只提到，未動'
const TASK_LINE = /^>\s*-\s*Task\s+(\d+(?:\.\d+)?)\s+-\s+(.+)（([^（）]*)）\s*$/
const TITLE_TASK = /Task\s+(\d+(?:\.\d+)?)/
const SUMMARY = 'dashboard/task-summary.md'
const known = atom({ plugin: 'task-band', key: 'known' } as const, {} as Record<string, KnownTask>)

/** The title and the status icon of Task n in table 3 of the task summary, or null when the summary or its row is not there. */
async function summaryRow($: EngineInterface, n: string): Promise<KnownTask | null> {
  try {
    const text = await $.fs.read(SUMMARY)
    const row = new RegExp(`^\\|\\s*(?:[├└]─\\s*)?\\[\\[Task ${n.replace('.', '\\.')}\\]\\]\\s*\\|\\s*\\d{4}-\\d{2}-\\d{2}\\s*\\|\\s*([^|]+?)\\s*\\|\\s*([^|\\s]+)\\s*\\|`, 'm')
    const m = row.exec(text)
    return m ? { title: m[1] ?? '', icon: m[2] ?? '' } : null
  } catch {
    return null
  }
}

/** Looks up the title and the icon of Task n and keeps them, so that drawing the band reads no file. */
async function learnTitle($: EngineInterface, n: string): Promise<void> {
  const row = await summaryRow($, n)
  if (row === null) return
  const prev = (await read($, known))[n]
  if (prev?.title !== row.title || prev?.icon !== row.icon) {
    await update($, known, all => ({ ...all, [n]: row }))
  }
}

async function refresh($: EngineInterface): Promise<void> {
  let next: Section
  let title: string | null = null
  try {
    const r = await $.mcp.call('ccd_session_mgmt', 'get_session', { session_id: 'self' })
    const text = r.content.map(c => (c.type === 'text' ? c.text : '')).join('')
    if (r.isError) {
      next = { name: null, error: text.slice(0, 120) || 'get_session failed' }
    } else {
      const data = JSON.parse(text) as { title?: string; group?: { name?: string } | null }
      next = { name: data.group?.name ?? null, error: null }
      title = data.title ?? null
    }
  } catch (err) {
    next = { name: null, error: String(err).slice(0, 120) }
  }
  const prev = await read($, section)
  if (prev.name !== next.name || prev.error !== next.error) {
    await update($, section, () => next)
  }
  if (title !== null && title !== (await read($, sessionTitle))) {
    await update($, sessionTitle, () => title)
  }
  const t = await read($, task)
  const n = t.kind === 'task' ? t.n : t.kind === 'unset' ? TITLE_TASK.exec(title ?? '')?.[1] : undefined
  if (n) await learnTitle($, n)
}

/**
 * The task the footer of a reply names: the first one the reply worked on, with
 * how many more it worked on; null when the footer says 無 or names tasks it only
 * mentioned; undefined when the reply has no footer.
 */
function footerTask(answer: string): CurrentTask | null | undefined {
  const at = answer.lastIndexOf(FOOTER)
  if (at < 0) return undefined
  const rest = answer.slice(at + FOOTER.length)
  const lines = rest.split('\n')
  if ((lines[0] ?? '').trim().startsWith('無')) return null
  const worked: { n: string; title: string }[] = []
  for (const line of lines.slice(1)) {
    const m = TASK_LINE.exec(line.trim())
    if (!m) {
      if (line.trim().startsWith('>')) continue
      break
    }
    if ((m[3] ?? '').includes(ONLY_NAMED)) continue
    worked.push({ n: m[1] ?? '', title: (m[2] ?? '').trim() })
  }
  const first = worked[0]
  return first ? { n: first.n, title: first.title, more: worked.length - 1 } : null
}

export const register: Register = on => {
  let polling = false

  on('session.start', async ($, e, next) => {
    const result = await next(e)
    void refresh($)
    if (!polling) {
      polling = true
      $.clock.every(POLL_MS, () => void refresh($))
    }
    return result
  })

  on('turn.complete', async ($, e, next) => {
    const found = footerTask(e.answer)
    if (found !== undefined) {
      const state: TaskState = found ? { kind: 'task', ...found } : { kind: 'none' }
      await update($, task, () => state)
      if (found) await learnTitle($, found.n)
    }
    void refresh($)
    return next(e)
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    if (e.props.hasSurvey) return next(e)
    const s = await read($, section)
    const t = await read($, task)
    const { Box, Text } = $.ui.resolve(e)

    const rows = await read($, known)
    const label = (n: string, fallback?: string) => {
      const row = rows[n]
      const title = row?.title ?? fallback
      return (row?.icon ? `${row.icon} ` : '') + `Task ${n}` + (title ? ` - ${title}` : '')
    }
    let taskText: string | null = null
    if (t.kind === 'task') {
      taskText = label(t.n, t.title) + (t.more > 0 ? ` +${t.more}` : '')
    } else if (t.kind === 'unset') {
      const n = TITLE_TASK.exec((await read($, sessionTitle)) ?? '')?.[1]
      if (n) taskText = label(n)
    }

    const sectionText = s.name ?? (s.error ? `section 讀不到（${s.error}）` : '未分組')
    return (
      <Box>
        <Text dimColor>{sectionText}</Text>
        {taskText ? <Text dimColor> ｜ </Text> : null}
        {taskText ? <Text bold>{taskText}</Text> : null}
      </Box>
    )
  })
}
