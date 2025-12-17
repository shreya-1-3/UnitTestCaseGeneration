import { useState } from "react";
import { generateTests } from "./api";


function App() {
const [file, setFile] = useState(null);
const [result, setResult] = useState(null);
const [language, setLanguage] = useState("python");


const submit = async () => {
  console.log("API call made")
const data = await generateTests(file, language);
setResult(data);
};


return (
<div style={{ padding: 20 }}>
<h2>Unit Test Case Generator</h2>


<select onChange={e => setLanguage(e.target.value)}>
  <option value="python">Python</option>
  <option value="csharp">C#</option>
  <option value="javascript">JavaScript</option>
  <option value="typescript">TypeScript</option>
</select>


<input type="file" onChange={e => setFile(e.target.files[0])} />
<button onClick={submit}>Generate Tests</button>


{result && (
      <>
      <h3>Generated Tests</h3>
      <pre>{result.generated_tests}</pre>
      </>
)}
</div>
);
}


export default App;