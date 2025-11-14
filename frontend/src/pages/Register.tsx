import React, { useState } from "react";
import api from "../lib/api";
import type { RegisterResponse } from "../types/api";
import { axiosDetail } from "../lib/errors";

export default function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setMsg(null);
    try {
      const { data } = await api.post<RegisterResponse>("/auth/register", { email, password });
      setMsg(`Registered: ${data.email}`);
    } catch (err: unknown) {
      setError(axiosDetail(err) ?? "Register failed");
    }
  };

  return (
    <div style={{ display: "grid", gap: 16 }}>
      <h2 style={{ marginBottom: 0 }}>Register</h2>
      <div style={{ background:"#fff", border:"1px solid #eee", borderRadius:12, padding:24, maxWidth:420, boxShadow:"0 2px 12px rgba(0,0,0,0.06)" }}>
        <form onSubmit={onSubmit} style={{ display: "grid", gap: 12 }}>
          <input style={{ padding:"10px 12px", borderRadius:8, border:"1px solid #ddd" }} placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} />
          <input style={{ padding:"10px 12px", borderRadius:8, border:"1px solid #ddd" }} placeholder="Password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
          <button style={{ padding:"10px 12px", borderRadius:8, border:"1px solid #333", background:"#111", color:"#fff" }} type="submit">Register</button>
        </form>
        {error && <p style={{ color: "crimson", marginTop: 8 }}>{error}</p>}
        {msg && <p style={{ color: "green", marginTop: 8 }}>{msg}</p>}
      </div>
    </div>
  );
}
