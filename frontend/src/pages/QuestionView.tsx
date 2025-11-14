import React, { useEffect, useState } from "react";
import axios from "axios";
import { useParams } from "react-router-dom";

type Q = { id: number; title: string; body_md: string; language: string; starter_code?: string | null };

export default function QuestionView() {
  const { slug } = useParams();
  const [q, setQ] = useState<Q | null>(null);
  const [code, setCode] = useState("");

  useEffect(() => {
    if (!slug) return;
    axios.get<Q>(`/api/questions/${slug}`).then(r => {
      setQ(r.data);
      setCode(r.data.starter_code || "");
    });
  }, [slug]);

  const submit = async () => {
    const token = localStorage.getItem("token");
    try {
      const { data } = await axios.post("/api/submissions/", {
        question_slug: slug,
        language: q?.language || "python",
        code
      }, {
        headers: token ? { Authorization: `Bearer ${token}` } : {}
      });
      alert(`Submission accepted. Verdict: ${(data as { verdict: string }).verdict}`);
    } catch (e: any) {
      alert(e?.response?.data?.detail || "Submit failed");
    }
  };

  if (!q) return <p>Loading...</p>;
return (
  <div style={{display:"grid", gap:16}}>
    <h2 style={{marginBottom:0}}>{q.title}</h2>
    <div style={{background:"#fff", border:"1px solid #eee", borderRadius:12, padding:16}}>
      <pre style={{whiteSpace:"pre-wrap", background:"#f6f6f6", padding:12, borderRadius:8, margin:0}}>{q.body_md}</pre>
    </div>
    <div style={{background:"#fff", border:"1px solid #eee", borderRadius:12, padding:16}}>
      <h3 style={{marginTop:0}}>Code</h3>
      <textarea value={code} onChange={(e)=>setCode(e.target.value)} rows={12}
        style={{width:"100%", fontFamily:"ui-monospace, SFMono-Regular, Menlo, monospace",
          border:"1px solid #ddd", borderRadius:8, padding:12}} />
      <div style={{marginTop:12}}>
        <button onClick={submit} style={{padding:"10px 12px", borderRadius:8, border:"1px solid #333", background:"#111", color:"#fff"}}>
          Submit
        </button>
      </div>
    </div>
  </div>
);

}
