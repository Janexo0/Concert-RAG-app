import { useState } from "react";
import { api } from "../api";

export default function QueryForm() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [context, setContext] = useState([]);

  async function handleQuery(e) {
    e.preventDefault();
    try {
      const res = await api.post("/query/", { question });
      setAnswer(res.data.answer);
      setContext(res.data.context);
    } catch {
      setAnswer("Error querying");
      setContext([]);
    }
  }

  return (
    <form onSubmit={handleQuery}>
      <h2>Ask a Question</h2>
      <input className="ask-content" value={question} onChange={e => setQuestion(e.target.value)} placeholder="Your question" />
      <button type="submit">Ask</button>
      {answer && <div>
        <strong>Answer:</strong> {answer}
        <br/>
        <strong>Context:</strong>
        <ul>
          {context.map((c, i) => <li key={i}>{c}</li>)}
        </ul>
      </div>}
    </form>
  );
}