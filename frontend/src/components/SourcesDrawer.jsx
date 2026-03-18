export default function SourcesDrawer({ turns }) {
  const latestSources =
    [...turns].reverse().find((t) => t.sources)?.sources ?? [];

  return (
    <aside className="w-80 border-l border-slate-800 bg-slate-950/70 p-4 overflow-y-auto">
      <h2 className="text-lg font-semibold mb-4">Sources</h2>
      {latestSources.length === 0 && (
        <p className="text-sm text-slate-500">No citations yet.</p>
      )}
      {latestSources.map((src, idx) => (
        <article key={idx} className="mb-4">
          <p className="font-medium text-emerald-400">{src.title}</p>
          <p className="text-xs text-slate-400">
            Persona: {src.persona ?? "general"} · Stage: {src.stage ?? "n/a"} ·
            Score: {src.score?.toFixed(3) ?? "-"}
          </p>
          <p className="text-sm mt-2 text-slate-200">{src.chunk}</p>
        </article>
      ))}
    </aside>
  );
}
