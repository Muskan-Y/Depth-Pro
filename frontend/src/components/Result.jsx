export default function Result({ data }) {
  if (!data) return null;

  return (
    <div>
      <h3>Detections:</h3>
      <ul>
        {data.detections.map((d) => (
          <li key={d.object_id}>
            BBox: {JSON.stringify(d.bbox)} — Depth: {d.depth_m.toFixed(2)} m
          </li>
        ))}
      </ul>
    </div>
  );
}
