const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function analyzeTicket(message) {
    const res = await fetch(`${API_BASE}/tickets/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
    });
    if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.detail || `Server error: ${res.status}`);
    }
    return res.json();
}

export async function fetchTickets(limit = 50) {
    const res = await fetch(`${API_BASE}/tickets?limit=${limit}`);
    if (!res.ok) throw new Error(`Server error: ${res.status}`);
    return res.json();
}
