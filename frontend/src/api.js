export async function uploadImage(file) {
  const form = new FormData();
  form.append("file", file);

  const res = await fetch("http://localhost:8000/process-image", {
    method: "POST",
    body: form
  });

  return await res.json();
}
