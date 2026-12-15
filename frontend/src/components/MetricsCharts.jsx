import {
  BarChart,
  Bar,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

const METRICS = [
  { name: "UIQM", color: "#22c55e" },
  { name: "UCIQE", color: "#38bdf8" },
  { name: "IE", color: "#a78bfa" },
];

function MetricsCharts({ inputMetrics = {}, algorithms = {} }) {
  const data = [
    { algorithm: "Input", ...inputMetrics },
    ...Object.entries(algorithms).map(([name, item]) => ({
      algorithm: name,
      ...(item.metrics || {}),
    })),
  ];

  return (
    <div className="charts-grid">
      {METRICS.map((metric) => {
        const hasData = data.some((d) => Number.isFinite(Number(d[metric.name])));

        return (
          <div className="chart-card" key={metric.name}>
            <h3>{metric.name} Comparison</h3>

            {hasData ? (
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={data} margin={{ top: 10, right: 20, left: 0, bottom: 10 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />

                  <XAxis
                    dataKey="algorithm"
                    stroke="#94a3b8"
                    tick={{ fontSize: 11 }}
                    interval={0}
                    angle={-30}
                    textAnchor="end"
                    height={80}
                  />
                  <YAxis stroke="#94a3b8" />

                  <Tooltip
                    cursor={{ fill: "rgba(148, 163, 184, 0.1)" }}
                    contentStyle={{
                      background: "#172033",
                      border: "1px solid #334155",
                      borderRadius: "8px",
                      color: "#e2e8f0",
                    }}
                    formatter={(v) => (Number.isFinite(Number(v)) ? Number(v).toFixed(4) : "N/A")}
                  />

                  <Bar dataKey={metric.name} radius={[4, 4, 0, 0]}>
                    {data.map((d, i) => (
                      // input bar in amber so it stands out
                      <Cell key={d.algorithm} fill={i === 0 ? "#fbbf24" : metric.color} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="chart-empty">{metric.name} not available.</div>
            )}
          </div>
        );
      })}
    </div>
  );
}

export default MetricsCharts;