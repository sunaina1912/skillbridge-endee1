import { useState } from "react";
import axios from "axios";
import PersonaSelector from "./components/PersonaSelector";
import ChatPanel from "./components/ChatPanel";
import SourcesDrawer from "./components/SourcesDrawer";

const API_BASE = import.meta.env.VITE_API_BASE ?? "http://localhost:8000";

function App() {
  const [persona, setPersona] = useState("general");
  const [turns, setTurns] = useState([]);
  const [loading, setLoading] = useState(false);

  const sendQuery = async (question) => {
    setLoading(true);
    setTurns((prev) => [...prev, { role: "user", content: question }]);
    try {
      const { data } = await axios.post(`${API_BASE}/api/query`, {
        question,
        persona,
      });
      setTurns((prev) => [
        ...prev,
        { role: "assistant", content: data.answer, sources: data.sources },
      ]);
    } catch (err) {
      setTurns((prev) => [
        ...prev,
        {
          role: "assistant",
          content: `Error: ${err.response?.data?.detail ?? err.message}`,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col">
      <header className="p-6 border-b border-slate-800 flex items-center justify-between">
        <h1 className="text-2xl font-semibold">SkillBridge</h1>
        <PersonaSelector persona={persona} onChange={setPersona} />
      </header>
      <main className="flex flex-1">
        <ChatPanel turns={turns} onSend={sendQuery} loading={loading} />
        <SourcesDrawer turns={turns} />
      </main>
    </div>
  );
}

export default App;
