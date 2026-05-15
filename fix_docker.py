import os

print("Fixing all Windows line endings in benchmark scripts...")
count = 0
for root, dirs, files in os.walk('benchmarks'):
    for file in files:
        if file.endswith('.sh'):
            filepath = os.path.join(root, file)
            with open(filepath, 'rb') as f:
                content = f.read()
            # Replace Windows CRLF with Linux LF
            with open(filepath, 'wb') as f:
                f.write(content.replace(b'\r\n', b'\n'))
            count += 1

print(f"Successfully fixed {count} shell scripts! You can now run any benchmark.")