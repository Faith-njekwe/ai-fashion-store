import { useState } from "react";

function ChatbotPage() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!input.trim() || loading) return;
    setLoading(true);
    setError(null);

    try {
      const response = await fetch("http://localhost:8000/api/chatbot/", {
        method: "POST",
        credentials: "include", // keeps session memory
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: input })
      });

      const data = await response.json();
      setMessages(prev => [...prev, { user: input, bot: data.response }]);
      setInput("");
    } catch (err) {
      setError("Failed to send message. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div style={{
      minHeight: "100vh",
      backgroundColor: "#ffffff",
      display: "flex",
      flexDirection: "column",
      alignItems: "center",
      padding: "2rem 1rem",
      justifyContent: "center",
    }}>
      {/* Header Section */}
      <div style={{
        textAlign: "center",
        marginBottom: "3rem",
        maxWidth: "800px"
      }}>
        <h1 className="gradient-text" style={{
          color: "#2b60d9",
          fontSize: "3.5rem",
          fontWeight: "600",
          marginBottom: "1rem",
          lineHeight: "1.2"
        }}>
          Talk to the stylist
        </h1>
        <p style={{
          fontSize: "1.25rem",
          color: "#686868",
          fontWeight: "400"
        }}>
          Describe what type of outfit you're looking for
        </p>
      </div>

      {/* Messages Section */}
      {messages.length > 0 && (
        <div style={{
          width: "100%",
          maxWidth: "800px",
          marginBottom: "2rem",
          flex: 1,
          overflowY: "auto"
        }}>
          {error && (
            <div style={{
              color: "#ef4444",
              marginBottom: "1rem",
              padding: "1rem",
              backgroundColor: "#fef2f2",
              border: "1px solid #fecaca",
              borderRadius: "8px"
            }}>
              {error}
            </div>
          )}
          <div style={{
            backgroundColor: "#f8fafc",
            borderRadius: "16px",
            padding: "1.5rem"
          }}>
            {messages.map((msg, i) => (
              <div key={i} style={{ marginBottom: "1.5rem" }}>
                <div style={{
                  marginBottom: "0.5rem",
                  padding: "1rem",
                  backgroundColor: "#e0f2fe",
                  borderRadius: "12px",
                  borderBottomRightRadius: "4px"
                }}>
                  <strong style={{ color: "#0369a1" }}>You:</strong> {msg.user}
                </div>
                <div style={{
                  padding: "1rem",
                  backgroundColor: "#ffffff",
                  borderRadius: "12px",
                  borderBottomLeftRadius: "4px",
                  border: "1px solid #e2e8f0"
                }}>
                  <strong style={{ color: "#3b82f6" }}>Stylist:</strong> {msg.bot}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Input Section */}
      <div style={{
        width: "100%",
        maxWidth: "800px"
      }}>
        <div className="ai-input-container" style={{
          display: "flex",
          alignItems: "flex-end",
          padding: "1rem",
          gap: "0.75rem",
          border: "1px solid #e2e8f0",
          borderRadius: "16px"
        }}>
          <div style={{ flex: 1 }}>
            <textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Describe the style, occasion, or look you're going for..."
              style={{
                width: "100%",
                border: "none",
                background: "transparent",
                resize: "none",
                outline: "none",
                fontSize: "1rem",
                lineHeight: "1.5",
                minHeight: "24px",
                maxHeight: "120px",
                overflow: "auto"
              }}
              rows={1}
              disabled={loading}
            />
          </div>

          <button
            onClick={sendMessage}
            disabled={loading || !input.trim()}
            style={{
              background: input.trim() ? "#3b82f6" : "#94a3b8",
              border: "none",
              color: "white",
              padding: "8px 12px",
              borderRadius: "12px",
              cursor: input.trim() ? "pointer" : "not-allowed",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              minWidth: "44px",
              height: "40px"
            }}
          >
            {loading ? "..." : (
              <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                <path d="M2,21L23,12L2,3V10L17,12L2,14V21Z" />
              </svg>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}

export default ChatbotPage;