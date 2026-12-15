const METRICS = ["UIQM", "UCIQE", "IE"];

const isNum = (v) => v !== null && v !== undefined && Number.isFinite(Number(v));
const fmt = (v) => (isNum(v) ? Number(v).toFixed(4) : "N/A");

function MetricsTable({ inputMetrics = {}, algorithms = {} }) {
  const rows = [
    { name: "Input Image", metrics: inputMetrics },
    ...Object.entries(algorithms).map(([name, data]) => ({
      name,
      metrics: data.metrics || {},
    })),
  ];

  // best value per metric, only among the algorithms (not the input)
  const best = {};
  METRICS.forEach((m) => {
    const vals = rows.slice(1).map((r) => r.metrics[m]).filter(isNum).map(Number);
    best[m] = vals.length ? Math.max(...vals) : null;
  });

  return (
    <div className="table-container">
      <table className="metrics-table">
        <thead>
          <tr>
            <th>Image / Algorithm</th>
            {METRICS.map((m) => (
              <th key={m}>{m}</th>
            ))}
          </tr>
        </thead>

        <tbody>
          {rows.map((row, i) => (
            <tr key={row.name}>
              <td>
                <strong>{row.name}</strong>
                {i === 0 && <span className="original-label">Original</span>}
              </td>

              {METRICS.map((m) => (
                <td
                  key={m}
                  className={i > 0 && isNum(row.metrics[m]) && Number(row.metrics[m]) === best[m] ? "best-value" : ""}
                >
                  {fmt(row.metrics[m])}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>

      <p className="table-note">
        Green = best among the algorithms (higher is better). N/A means the
        metric wasn't in the backend response.
      </p>
    </div>
  );
}

export default MetricsTable;