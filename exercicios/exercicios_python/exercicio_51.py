# Exercício 51 - Usando a biblioteca subprocess - Baseado na aula do curso do professor Otávio Miranda.
import subprocess
import sys


cmd = ['ping', '127.0.0.1', '-c', '4']
if sys.platform == 'win32':
    cmd = ['ping', '127.0.0.1']

process = subprocess.run(
    cmd,
    capture_output=True,
    text=True,
    encoding='cp850',
)

print(process.args)
print(process.stderr)
print(process.stdout)
print(process.returncode)
print(sys.platform)
