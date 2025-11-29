from pathlib import Path
from os import path

print(path.abspath('.'))

print(type(path))


print(Path('.').absolute())

print(type(Path))


file_path = Path('text.txt')

print([m for m in dir(file_path)
       if not m.startswith('_')])


print(Path.cwd())


print(Path('usr'). joinpath('local').joinpath('bin'))

print(Path('usr') / 'local' / 'bin')


print(Path('main.py').exists())

print(Path('/Users/alex/Desktop').exists())


print(Path('main.py').is_file())

print(Path('/Users/alex/Desktop').exists())


for f in Path('.').iterdir():
    print(f)
