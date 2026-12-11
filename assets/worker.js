importScripts('https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.js');
let runtime;
loadPyodide({stdout:text=>postMessage({type:'output',text}),stderr:text=>postMessage({type:'output',text})}).then(p=>{runtime=p;postMessage({type:'ready'})}).catch(e=>postMessage({type:'error',text:String(e)}));
onmessage=async e=>{try{await runtime.runPythonAsync(e.data);postMessage({type:'done'})}catch(err){postMessage({type:'error',text:String(err)})}};