import React, { useEffect, useState } from "react";
import axios from "axios";
import { Link } from "react-router-dom";

type Q = { id: number; title: string; slug: string; difficulty: string };

export default function Questions() {
  const [items, setItems] = useState<Q[]>([]);

  useEffect(() => {
    axios.get<Q[]>("/api/questions/").then(r => setItems(r.data));
  }, []);

  return (
    <div>
      <h2>Questions</h2>
      <ul>
        {items.map(q => (
          <li key={q.id}>
            <Link to={`/q/${q.slug}`}>{q.title}</Link> — <em>{q.difficulty}</em>
          </li>
        ))}
      </ul>
    </div>
  );
}

// need to connect the new UI and set up new structure for questions and question view pages
