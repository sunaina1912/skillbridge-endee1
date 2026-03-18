import { useState } from "react";
import clsx from "clsx";

export default function ChatPanel({ turns, onSend, loading }) {
  const [input, setInput] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!input.trim()) return;
    onSend(input.trim());
    setInput("");
  };

  return (
    <section className="flex-1 flex flex-col">
      <div className="flex-1 overflow-y-auto p-6 space-y-6">
        {turns.map((turn, idx) => (
          <div
            key={idx}
            className={clsx(
              "rounded-lg p-4 max-w-3xl",
              turn.role === "user"
                ? "bg-slate-800 self-end"
                : "bg-slate-900 self-start",
            )}
          >
            {turn.content}
          </div>
        ))}
        {loading && <div className="text-sm text-slate-400">Thinking…</div>}
      </div>
      <form
        onSubmit={handleSubmit}
        className="p-4 border-t border-slate-800 flex gap-3"
      >
        <input
          className="flex-1 rounded-md bg-slate-900 border border-slate-700 px-3 py-2"
          placeholder="Ask about interviews, negotiations, etc."
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />
        <button
          className="bg-emerald-500 text-black px-4 py-2 rounded-md disabled:opacity-40"
          disabled={loading}
        >
          Send
        </button>
      </form>
    </section>
  );
}
