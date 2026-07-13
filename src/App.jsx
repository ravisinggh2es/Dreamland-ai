import React, { useState } from "react";

function App() {
  const [userInput, setUserInput] = useState("");
  const [reply, setReply] = useState(
    "Hello! Where would you like to travel?"
  );

  const handleChat = (e) => {
    const value = e.target.value;
    setUserInput(value);

    if (value.toLowerCase().includes("kashmir")) {
      setReply(
        "🏔️ Kashmir Package: 5 Nights / 6 Days for ₹18,999"
      );
    } else if (value.toLowerCase().includes("goa")) {
      setReply(
        "🏖️ Goa Package: 3 Nights / 4 Days for ₹9,999"
      );
    } else if (value.toLowerCase().includes("dubai")) {
      setReply(
        "🏙️ Dubai Package: 4 Nights / 5 Days for ₹49,999"
      );
    } else if (value === "") {
      setReply(
        "Hello! Where would you like to travel?"
      );
    } else if (value.toLowerCase().includes("thailand")) {
     setReply("🌴 Thailand Package: 5 Nights / 6 Days for ₹39,999");
    
    }else if (value.toLowerCase().includes("maldives")) {
     setReply("🏝️ Maldives Package: 4 Nights / 5 Days for ₹59,999");
    
    }else {
      setReply(
        "Please choose Kashmir, Goa, Thailand, Maldives or Dubai."
      );

    }
  };

  return (
    <div>
      {/* Hero Section */}
      <section
        style={{
          background: "#eaf6ff",
          padding: "80px 20px",
          textAlign: "center",
        }}
      >
        <h1 style={{ fontSize: "50px" }}>
          Explore The World With Dreamland Travels
        </h1>

        <p style={{ fontSize: "20px" }}>
          Your AI Travel Assistant
        </p>

        <button
          style={{
            background: "#2563eb",
            color: "white",
            border: "none",
            padding: "12px 25px",
            borderRadius: "5px",
            cursor: "pointer",
          }}
        >
          Plan My Trip
        </button>
      </section>

      {/* Popular Destinations */}
      <section style={{ padding: "40px" }}>
        <h2 style={{ textAlign: "center" }}>
          Popular Destinations
        </h2>

        <div
          style={{
            display: "flex",
            justifyContent: "center",
            gap: "20px",
            flexWrap: "wrap",
            marginTop: "30px",
          }}
        >
          <div
            style={{
              border: "1px solid #ddd",
              padding: "20px",
              width: "250px",
              borderRadius: "10px",
              textAlign: "center",
            }}
          >
            <h3>🏔️ Kashmir</h3>
            <p>5N / 6D Package</p>
            <h4>₹18,999</h4>
          </div>

          <div
            style={{
              border: "1px solid #ddd",
              padding: "20px",
              width: "250px",
              borderRadius: "10px",
              textAlign: "center",
            }}
          >
            <h3>🏖️ Goa</h3>
            <p>3N / 4D Package</p>
            <h4>₹9,999</h4>
          </div>

          <div
            style={{
              border: "1px solid #ddd",
              padding: "20px",
              width: "250px",
              borderRadius: "10px",
              textAlign: "center",
            }}
          >
            <h3>🏙️ Dubai</h3>
            <p>4N / 5D Package</p>
            <h4>₹49,999</h4>
          </div>
        </div>
      </section>

      {/* AI Travel Assistant */}
      <section
        style={{
          padding: "40px",
          textAlign: "center",
        }}
      >
        <h2>AI Travel Assistant</h2>

        <div
          style={{
            maxWidth: "600px",
            margin: "20px auto",
            border: "1px solid #ddd",
            padding: "20px",
            borderRadius: "10px",
            background: "#f9f9f9",
          }}
        >
          <p>
            <b>Bot:</b> {reply}
          </p>

          <input
            type="text"
            value={userInput}
            onChange={handleChat}
            placeholder="Type Kashmir, Goa, Dubai..."
            style={{
              width: "80%",
              padding: "10px",
              marginTop: "10px",
            }}
          />
        </div>
      </section>
    </div>
  );
}

export default App;