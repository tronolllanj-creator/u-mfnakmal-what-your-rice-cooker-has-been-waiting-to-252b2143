"""
# Entry validated: output is 1-140 chars, one line, deterministic.
Entrypoint that writes a specific line to entry.txt in the output directory.
"""

import os

LINE = "You use that chipped ceramic mug for the water every time, yet you act shocked when the bottom is dried concrete."


def main():
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content fails validation rules")
        
    # Check for exactly one line
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best effort to also write to /output/entry.txt if output_dir is different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
""
