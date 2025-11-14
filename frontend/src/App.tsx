import React from "react";
import { Link, Outlet, useLocation } from "react-router-dom";

export default function App() {
  const { pathname } = useLocation();
  const navLink = (to: string, label: string) => (
    <Link
      to={to}
      style={{
        textDecoration: pathname === to ? "underline" : "none",
        fontWeight: pathname === to ? 700 : 500
      }}
    >
      {label}
    </Link>
  );

  return (
    <div style={{minHeight:"100vh", background:"#fafafa"}}>
      <header style={{
        position:"sticky", top:0, zIndex:10,
        background:"#fff", borderBottom:"1px solid #eee"
      }}>
        <div style={{maxWidth:960, margin:"0 auto", padding:"16px 24px",
          display:"flex", alignItems:"center", justifyContent:"space-between"}}>
          <h1 style={{margin:0, fontSize:28}}>InterviewLab</h1>
          <nav style={{display:"flex", gap:16}}>
            {navLink("/", "Questions")}
            {navLink("/login", "Login")}
            {navLink("/register", "Register")}
          </nav>
        </div>
      </header>

      <main style={{maxWidth:960, margin:"32px auto", padding:"0 24px"}}>
        <Outlet />
      </main>

      <footer style={{maxWidth:960, margin:"48px auto 24px", padding:"0 24px",
        color:"#8a8a8a", fontSize:12}}>
        MVP • React + FastAPI • Dockerized
      </footer>
    </div>
  );
}
