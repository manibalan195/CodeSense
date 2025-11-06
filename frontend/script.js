const API_URL = "http://localhost:8000";

async function loginUser() {
  const username = document.getElementById("username").value.trim();
  const password = document.getElementById("password").value.trim();
  const msg = document.getElementById("message");

  if (!username || !password) {
    msg.textContent = "⚠️ Please enter both username and password.";
    return;
  }

  msg.textContent = "🔍 Verifying user...";

  try {
    const response = await fetch(`${API_URL}/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });

    const data = await response.json();

    if (response.ok) {
      msg.style.color = "green";
      msg.textContent = "✅ Login successful! Redirecting...";
      setTimeout(() => {
        localStorage.setItem("username", username);
        window.location.href = "dashboard.html";
      }, 1500);
    } else {
      msg.textContent = "❌ " + (data.detail || "Invalid credentials.");
    }
  } catch (err) {
    msg.textContent = "⚠️ Error connecting to server.";
  }
}

async function signupUser() {
  const username = document.getElementById("username").value.trim();
  const password = document.getElementById("password").value.trim();
  const msg = document.getElementById("message");

  if (!username || !password) {
    msg.textContent = "⚠️ Please fill all fields.";
    return;
  }

  msg.textContent = "🕒 Creating account...";

  try {
    const response = await fetch(`${API_URL}/signup`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });

    const data = await response.json();

    if (response.ok) {
      msg.style.color = "green";
      msg.textContent = "✅ Signup successful! Please log in.";
    } else {
      msg.textContent = "❌ " + (data.detail || "Signup failed.");
    }
  } catch (err) {
    msg.textContent = "⚠️ Server connection error.";
  }
}
