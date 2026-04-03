import { useState } from "react";
import { analyzeTicket } from "../api/tickets";

const PLACEHOLDER = `e.g. "My account was hacked and I'm seeing unauthorized charges on my invoice. Please help ASAP!"`;

export default function TicketForm({ onResult }) {
    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError(null);
        if (!message.trim() || message.trim().length < 5) {
            setError("Please enter at least 5 characters.");
            return;
        }
        setLoading(true);
        try {
            const result = await analyzeTicket(message.trim());
            onResult(result);
            setMessage("");
        } catch (err) {
            setError(err.message || "Something went wrong. Is the backend running?");
        } finally {
            setLoading(false);
        }
    };

    return (
        <form className="ticket-form" onSubmit={handleSubmit}>
            <label htmlFor="ticket-input" className="form-label">
                Describe your support issue
            </label>
            <textarea
                id="ticket-input"
                className="ticket-textarea"
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                placeholder={PLACEHOLDER}
                rows={5}
                disabled={loading}
                maxLength={5000}
            />
            <div className="form-footer">
                <span className="char-count">{message.length} / 5000</span>
                <button type="submit" className="submit-btn" disabled={loading}>
                    {loading ? (
                        <span className="btn-inner">
                            <span className="spinner" />
                            Analyzing…
                        </span>
                    ) : (
                        <span className="btn-inner">Analyze Ticket</span>
                    )}
                </button>
            </div>
            {error && <div className="form-error">{error}</div>}
        </form>
    );
}
