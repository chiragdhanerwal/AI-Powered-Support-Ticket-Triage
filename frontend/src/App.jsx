import { useState, useEffect, useCallback } from "react";
import TicketForm from "./components/TicketForm";
import ResultPanel from "./components/ResultPanel";
import TicketTable from "./components/TicketTable";
import { fetchTickets } from "./api/tickets";
import "./App.css";

export default function App() {
  const [latestResult, setLatestResult] = useState(null);
  const [tickets, setTickets] = useState([]);
  const [fetchError, setFetchError] = useState(null);
  const [loading, setLoading] = useState(true);

  const loadTickets = useCallback(async () => {
    try {
      const data = await fetchTickets();
      setTickets(data);
      setFetchError(null);
    } catch (err) {
      setFetchError("Could not load ticket history. Is the backend running?");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadTickets();
  }, [loadTickets]);

  const handleResult = (result) => {
    setLatestResult(result);
    // Prepend to local list for instant feedback
    setTickets((prev) => [result, ...prev]);
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="app-header">
        <div className="header-content">
          <div className="logo">
            <span className="logo-icon">🎫</span>
            <span className="logo-text">TicketAI</span>
          </div>
          <p className="header-subtitle">Intelligent support ticket classifier · No external APIs</p>
        </div>
      </header>

      <main className="app-main">
        {/* Analyze section */}
        <section className="section analyze-section">
          <h1 className="section-title">Analyze a Support Ticket</h1>
          <p className="section-desc">
            Paste your ticket message below. The local NLP engine will classify it, assign priority, and detect urgency.
          </p>
          <TicketForm onResult={handleResult} />
          {latestResult && <ResultPanel result={latestResult} />}
        </section>

        {/* History section */}
        <section className="section history-section">
          <div className="history-header">
            <h2 className="section-title">Ticket History</h2>
            <button className="refresh-btn" onClick={loadTickets} title="Refresh">
              ↻ Refresh
            </button>
          </div>
          {fetchError && <div className="fetch-error">{fetchError}</div>}
          {loading ? (
            <div className="loading-row">
              <span className="spinner" /> Loading tickets…
            </div>
          ) : (
            <TicketTable tickets={tickets} />
          )}
        </section>
      </main>

      <footer className="app-footer">
        <p>TicketAI · Built with FastAPI + React · Local NLP only</p>
      </footer>
    </div>
  );
}
