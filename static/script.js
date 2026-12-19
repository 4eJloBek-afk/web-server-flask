const out = document.getElementById("output");

async function show(url, options) {
    try {
        const res = await fetch(url, options);
        const data = await res.json();
        out.textContent = `${options?.method || "GET"} ${url} → ${res.status}\n\n` +
                          JSON.stringify(data, null, 2);
    } catch (e) {
        out.textContent = "Ошибка: " + e.message;
    }
}

const testHello  = () => show("/api/hello?name=Студент");
const testTime   = () => show("/api/time");
const testUsers  = () => show("/api/users");
const testCreateUser = () => show("/api/users", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: "Алексей", email: "alex@example.com" })
});