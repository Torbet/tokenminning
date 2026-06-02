import { useQueryClient } from "@tanstack/react-query";
import { Check, CircleAlert, Loader2, Trophy } from "lucide-react";
import { FormEvent, useMemo, useState } from "react";

import { api, type Attempt } from "../lib/api";
import { name as loadName, setName, sid as loadSid } from "../lib/id";
import { estimate } from "../lib/tokens";
import { Badge } from "../components/ui/badge";
import { Button } from "../components/ui/button";
import { Input } from "../components/ui/input";
import { Textarea } from "../components/ui/textarea";

export function Game() {
  const qc = useQueryClient();
  const [sid] = useState(loadSid);
  const [name, updateName] = useState(loadName);
  const [prompt, setPrompt] = useState("");
  const [err, setErr] = useState("");
  const live = useMemo(() => estimate(prompt), [prompt]);
  const question = api.useQuery("get", "/api/question", { params: { query: { sid } } });
  const board = api.useQuery("get", "/api/board");
  const attempt = api.useMutation("post", "/api/attempt");
  const q = question.data;
  const rows = board.data?.rows ?? [];
  const attempts = q?.attempts ?? [];
  const busy = question.isPending || board.isPending || attempt.isPending;
  const latest = attempts[0];

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (!prompt.trim() || !q || busy) return;
    setErr("");
    try {
      setName(name);
      await attempt.mutateAsync({ body: { prompt: prompt.trim(), name: name.trim(), sid } });
      setPrompt("");
      await qc.invalidateQueries();
    } catch (error) {
      setErr(readError(error));
    }
  }

  const left = latest?.left ?? q?.left;
  const best = latest?.best ?? q?.best;
  const done = left === 0;
  const loadErr = question.error || board.error;

  return (
    <main className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-4 py-5 sm:px-6 lg:px-8">
      <header className="flex items-center justify-between border-b border-line pb-4">
        <div>
          <p className="text-xs font-bold uppercase tracking-[0.24em] text-gold">Daily prompt puzzle</p>
          <h1 className="font-serif text-3xl font-bold text-ink sm:text-4xl">Tokenminning</h1>
        </div>
        <div className="flex items-center gap-2">
          <Badge tone="gold">{q ? new Date(`${q.day}T12:00:00`).toLocaleDateString(undefined, { month: "short", day: "numeric" }) : "Today"}</Badge>
          <Badge>{left != null ? `${left}/6 left` : "..."}</Badge>
        </div>
      </header>

      <section className="grid flex-1 gap-6 py-7 lg:grid-cols-[minmax(0,1fr)_360px]">
        <div className="rounded-md border border-line bg-card p-5 shadow-soft sm:p-7">
          <div className="mb-7 border-b border-line pb-6">
            <p className="mb-3 text-sm font-semibold uppercase tracking-[0.18em] text-mute">Question</p>
            <h2 className="font-serif text-3xl leading-tight text-ink sm:text-5xl">{q?.text ?? "Loading today's question..."}</h2>
          </div>

          <form onSubmit={submit} className="space-y-4">
            <div className="flex flex-col gap-3 sm:flex-row">
              <Input
                aria-label="Player name"
                className="sm:w-48"
                value={name}
                maxLength={32}
                onChange={(event) => updateName(event.target.value)}
              />
              <div className="flex flex-1 items-center justify-between rounded-md border border-line bg-bg px-3 text-sm text-mute">
                <span>Live estimate</span>
                <strong className="text-ink">{live} tokens</strong>
              </div>
            </div>
            <Textarea
              aria-label="Prompt"
              value={prompt}
              maxLength={280}
              placeholder="Write the shortest prompt that still gets the model to answer correctly..."
              onChange={(event) => setPrompt(event.target.value)}
            />
            {err || loadErr ? (
              <div className="flex items-center gap-2 rounded-md border border-red/30 bg-red/10 px-3 py-2 text-sm text-red">
                <CircleAlert size={16} /> {err || readError(loadErr)}
              </div>
            ) : null}
            <div className="flex items-center justify-between gap-3">
              <p className="text-sm text-mute">{best ? `Best correct score: ${best} tokens` : "Shortest correct prompt wins."}</p>
              <Button disabled={busy || done || !prompt.trim()}>
                {busy ? <Loader2 className="mr-2 animate-spin" size={16} /> : null}
                Submit
              </Button>
            </div>
          </form>

          <div className="mt-7 space-y-3">
            {attempts.length === 0 ? (
              <div className="rounded-md border border-dashed border-line p-4 text-sm text-mute">Your attempts will appear here.</div>
            ) : (
              attempts.map((attempt) => <AttemptRow key={attempt.n} attempt={attempt} />)
            )}
          </div>
        </div>

        <aside className="rounded-md border border-line bg-card p-5 shadow-soft">
          <div className="mb-4 flex items-center justify-between">
            <h2 className="font-serif text-2xl font-bold">Board</h2>
            <Trophy size={20} className="text-gold" />
          </div>
          <div className="space-y-2">
            {rows.length === 0 ? (
              <p className="rounded-md border border-dashed border-line p-4 text-sm text-mute">No correct scores yet.</p>
            ) : (
              rows.map((row) => (
                <div key={`${row.rank}-${row.created}`} className="grid grid-cols-[32px_1fr_auto] gap-3 rounded-md border border-line bg-bg p-3 text-sm">
                  <span className="font-bold text-gold">#{row.rank}</span>
                  <div className="min-w-0">
                    <p className="truncate font-semibold">{row.name}</p>
                    <p className="truncate text-mute">{row.prompt}</p>
                  </div>
                  <strong>{row.tokens}</strong>
                </div>
              ))
            )}
          </div>
        </aside>
      </section>
    </main>
  );
}

function readError(error: unknown) {
  if (!error) return "Something went wrong";
  if (error instanceof Error) return error.message;
  if (typeof error === "object" && "detail" in error && typeof error.detail === "string") return error.detail;
  return "Something went wrong";
}

function AttemptRow({ attempt }: { attempt: Attempt }) {
  return (
    <div className="rounded-md border border-line bg-bg p-4">
      <div className="mb-2 flex items-center justify-between gap-3">
        <Badge tone={attempt.correct ? "good" : "bad"}>
          {attempt.correct ? <Check className="mr-1" size={13} /> : null}
          {attempt.correct ? "Correct" : "Miss"}
        </Badge>
        <span className="text-sm font-bold">{attempt.tokens} tokens</span>
      </div>
      <p className="text-sm font-semibold">{attempt.prompt}</p>
      <p className="mt-1 text-sm text-mute">Model: {attempt.reply || "No reply"}</p>
    </div>
  );
}
