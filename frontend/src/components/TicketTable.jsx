const PRIORITY_META = {
    P0: { cls: "badge-p0", label: "P0" },
    P1: { cls: "badge-p1", label: "P1" },
    P2: { cls: "badge-p2", label: "P2" },
    P3: { cls: "badge-p3", label: "P3" },
};

const CATEGORY_ICON = {
    Billing: "💳",
    Technical: "🔧",
    Account: "👤",
    "Feature Request": "✨",
    Security: "🔐",
    Other: "📋",
};

function formatDate(iso) {
    const d = new Date(iso);
    return d.toLocaleString(undefined, {
        month: "short", day: "numeric",
        hour: "2-digit", minute: "2-digit",
    });
}

function truncate(str, max = 80) {
    return str && str.length > max ? str.slice(0, max) + "…" : str;
}

export default function TicketTable({ tickets }) {
    if (!tickets || tickets.length === 0) {
        return (
            <div className="empty-state">
                <span className="empty-icon">📭</span>
                <p>No tickets yet. Analyze your first ticket above!</p>
            </div>
        );
    }

    return (
        <div className="table-wrapper">
            <table className="tickets-table">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Message</th>
                        <th>Category</th>
                        <th>Priority</th>
                        <th>Urgent</th>
                        <th>Confidence</th>
                        <th>Submitted</th>
                    </tr>
                </thead>
                <tbody>
                    {tickets.map((t) => {
                        const pm = PRIORITY_META[t.priority] || { cls: "", label: t.priority };
                        const icon = CATEGORY_ICON[t.category] || "📋";
                        return (
                            <tr key={t.id} className={t.category === "Security" ? "row-security" : ""}>
                                <td className="td-id">{t.id}</td>
                                <td className="td-msg" title={t.message}>{truncate(t.message)}</td>
                                <td className="td-cat">
                                    <span className="cat-cell">{icon} {t.category}</span>
                                </td>
                                <td>
                                    <span className={`table-badge ${pm.cls}`}>{pm.label}</span>
                                </td>
                                <td className="td-urgent">
                                    {t.is_urgent ? <span className="urgent-flame">🔥</span> : <span className="dot-normal">·</span>}
                                </td>
                                <td>
                                    <div className="table-conf-row">
                                        <div className="table-conf-bar">
                                            <div
                                                className="table-conf-fill"
                                                style={{ width: `${Math.round(t.confidence * 100)}%` }}
                                            />
                                        </div>
                                        <span className="table-conf-pct">{Math.round(t.confidence * 100)}%</span>
                                    </div>
                                </td>
                                <td className="td-date">{formatDate(t.created_at)}</td>
                            </tr>
                        );
                    })}
                </tbody>
            </table>
        </div>
    );
}
