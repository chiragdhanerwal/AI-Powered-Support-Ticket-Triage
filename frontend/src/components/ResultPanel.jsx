const PRIORITY_META = {
    P0: { label: "P0 — Critical", cls: "priority-p0" },
    P1: { label: "P1 — High", cls: "priority-p1" },
    P2: { label: "P2 — Medium", cls: "priority-p2" },
    P3: { label: "P3 — Low", cls: "priority-p3" },
};

const CATEGORY_ICON = {
    Billing: "💳",
    Technical: "🔧",
    Account: "👤",
    "Feature Request": "✨",
    Security: "🔐",
    Other: "📋",
};

export default function ResultPanel({ result }) {
    if (!result) return null;

    const pMeta = PRIORITY_META[result.priority] || { label: result.priority, cls: "" };
    const confidence = Math.round(result.confidence * 100);
    const icon = CATEGORY_ICON[result.category] || "📋";

    return (
        <div className="result-panel">
            <h2 className="result-title">Analysis Result</h2>

            <div className="result-grid">
                {/* Category */}
                <div className="result-card category-card">
                    <span className="card-icon">{icon}</span>
                    <div>
                        <div className="card-label">Category</div>
                        <div className="card-value">{result.category}</div>
                    </div>
                </div>

                {/* Priority */}
                <div className="result-card">
                    <span className="card-icon">🚦</span>
                    <div>
                        <div className="card-label">Priority</div>
                        <span className={`priority-badge ${pMeta.cls}`}>{pMeta.label}</span>
                    </div>
                </div>

                {/* Urgency */}
                <div className="result-card">
                    <span className="card-icon">{result.is_urgent ? "🔥" : "🟢"}</span>
                    <div>
                        <div className="card-label">Urgency</div>
                        <div className={`card-value ${result.is_urgent ? "urgent-yes" : "urgent-no"}`}>
                            {result.is_urgent ? "Urgent" : "Normal"}
                        </div>
                    </div>
                </div>

                {/* Confidence */}
                <div className="result-card confidence-card">
                    <span className="card-icon">🎯</span>
                    <div style={{ width: "100%" }}>
                        <div className="card-label">Confidence</div>
                        <div className="confidence-row">
                            <div className="confidence-bar-track">
                                <div
                                    className="confidence-bar-fill"
                                    style={{ width: `${confidence}%` }}
                                />
                            </div>
                            <span className="confidence-pct">{confidence}%</span>
                        </div>
                    </div>
                </div>
            </div>

            {/* Keywords */}
            {result.keywords && result.keywords.length > 0 && (
                <div className="keywords-section">
                    <div className="card-label">Matched Keywords</div>
                    <div className="keywords-chips">
                        {result.keywords.map((kw) => (
                            <span key={kw} className="keyword-chip">{kw}</span>
                        ))}
                    </div>
                </div>
            )}

            {/* Signals */}
            {result.signals && result.signals.length > 0 && (
                <div className="keywords-section">
                    <div className="card-label">Priority Signals</div>
                    <div className="keywords-chips">
                        {result.signals.map((s) => (
                            <span key={s} className="signal-chip">{s}</span>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
}
