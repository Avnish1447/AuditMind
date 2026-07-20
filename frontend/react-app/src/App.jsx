import React from "react";
import { Activity, Brain, Database, MessageSquareText } from "lucide-react";
import { createRoot } from "react-dom/client";
import "./index.css";

const recommendations = [
  { product: "Travel Credit Card", score: "78%", signal: "High travel spend" },
  { product: "Term Deposit", score: "42%", signal: "Stable surplus balance" },
  { product: "Personal Loan", score: "31%", signal: "Low debt utilization" },
];

function App() {
  return (
    <main className="min-h-screen bg-zinc-50 text-zinc-950">
      <header className="border-b border-zinc-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-wide text-teal-700">AIH Community Project</p>
            <h1 className="text-xl font-semibold">Multi-Agent Recommendation System</h1>
          </div>
          <button className="rounded-md bg-zinc-950 px-4 py-2 text-sm font-medium text-white">Sync Data</button>
        </div>
      </header>

      <section className="mx-auto grid max-w-6xl gap-6 px-6 py-8 lg:grid-cols-[1.2fr_0.8fr]">
        <div className="rounded-lg border border-zinc-200 bg-white p-5">
          <div className="mb-5 flex items-center gap-2">
            <Brain className="h-5 w-5 text-teal-700" />
            <h2 className="text-lg font-semibold">Recommended Next Best Actions</h2>
          </div>
          <div className="space-y-3">
            {recommendations.map((item) => (
              <article key={item.product} className="grid grid-cols-[1fr_auto] gap-4 rounded-md border border-zinc-200 p-4">
                <div>
                  <h3 className="font-medium">{item.product}</h3>
                  <p className="text-sm text-zinc-600">{item.signal}</p>
                </div>
                <strong className="text-lg text-teal-700">{item.score}</strong>
              </article>
            ))}
          </div>
        </div>

        <aside className="space-y-4">
          <div className="rounded-lg border border-zinc-200 bg-white p-5">
            <div className="mb-3 flex items-center gap-2">
              <MessageSquareText className="h-5 w-5 text-indigo-700" />
              <h2 className="font-semibold">LLM Pitch</h2>
            </div>
            <p className="text-sm leading-6 text-zinc-700">
              The customer spends heavily on travel and has no current credit card. Lead with rewards, transparent fees,
              and convenient activation.
            </p>
          </div>
          <div className="grid grid-cols-2 gap-4">
            <Metric icon={<Database />} label="Data source" value="Postgres" />
            <Metric icon={<Activity />} label="Model" value="CatBoost" />
          </div>
        </aside>
      </section>
    </main>
  );
}

function Metric({ icon, label, value }) {
  return (
    <div className="rounded-lg border border-zinc-200 bg-white p-4">
      {React.cloneElement(icon, { className: "mb-3 h-5 w-5 text-teal-700" })}
      <p className="text-xs text-zinc-500">{label}</p>
      <p className="font-semibold">{value}</p>
    </div>
  );
}

createRoot(document.getElementById("root")).render(<App />);

