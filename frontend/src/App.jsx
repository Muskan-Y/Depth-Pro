import { useState } from "react";
import UploadBox from "./components/UploadBox";
import Result from "./components/Result";
import { uploadImage } from "./api";

export default function App() {
  const [result, setResult] = useState(null);

  const handleUpload = async (file) => {
    const res = await uploadImage(file);
    setResult(res);
  };

  return (
    <div>
      <h1>Depth + Object Detection</h1>
      <UploadBox onUpload={handleUpload} />
      <Result data={result} />
    </div>
  );
}
