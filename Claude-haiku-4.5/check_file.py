import sys

# Read file
with open('tests/test_image_processor.py', 'rb') as f:
    content = f.read()

print(f'File size: {len(content)}')
print(f'Null bytes: {content.count(b"\x00")}')

if b'\x00' in content:
    # Find where the null bytes are
    idx = content.find(b'\x00')
    print(f'First null byte at position: {idx}')
    print(f'Context: {content[max(0, idx-50):idx+50]}')
