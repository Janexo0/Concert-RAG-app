import { useState } from "react";
import { api } from "../api";

export default function IngestForm() {
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");
  const [msg, setMsg] = useState("");

  async function handleIngest(e) {
    e.preventDefault();
    try {
      const res = await api.post("/ingest/", { title, content });
      setMsg("Ingested! Summary: " + res.data.summary);
    } catch (err) {
      setMsg("Error ingesting document");
    }
  }

  return (
    <form onSubmit={handleIngest}>
      <h2>Ingest Concert</h2>
      <input className="post-title" placeholder="Title" value={title} onChange={e => setTitle(e.target.value)} />
      <textarea className="post-content" placeholder="Content" value={content} onChange={e => setContent(e.target.value)} />
      <button type="submit">Ingest</button>
      {msg && <div className="form-message">{msg}</div>}
    </form>
  );
}