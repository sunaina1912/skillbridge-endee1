const personas = [
  { value: "general", label: "General" },
  { value: "software_engineer", label: "Software Engineer" },
  { value: "data_science", label: "Data Science" },
  { value: "product_manager", label: "Product Manager" },
];

export default function PersonaSelector({ persona, onChange }) {
  return (
    <select
      className="bg-slate-900 border border-slate-700 rounded-md px-3 py-2"
      value={persona}
      onChange={(e) => onChange(e.target.value)}
    >
      {personas.map((p) => (
        <option key={p.value} value={p.value}>
          {p.label}
        </option>
      ))}
    </select>
  );
}
