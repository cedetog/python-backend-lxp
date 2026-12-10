const button = document.querySelector('#run');
const status = document.querySelector('#status');
const output = document.querySelector('#output');
let runtime;

button.addEventListener('click', async () => {
  button.disabled = true;
  status.textContent = 'Загрузка Python…';
  output.textContent = '';
  output.hidden = true;
  try {
    if (!runtime) {
      const response = await fetch('kt4/main.py');
      if (!response.ok) throw new Error('Исходный файл недоступен.');
      const source = await response.text();
      const python = await loadPyodide({indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.28.3/full/'});
      python.FS.writeFile('/solution.py', source);
      runtime = python;
    }
    runtime.setStdout({batched: line => { output.textContent += line + '\n'; }});
    runtime.runPython("import runpy\nrunpy.run_path('/solution.py', run_name='__main__')");
    output.hidden = false;
    status.textContent = 'Программа выполнена.';
  } catch (error) {
    status.textContent = 'Запуск не завершился. Проверьте соединение и повторите попытку.';
    console.error(error);
  } finally {
    button.disabled = false;
  }
});
