#!/usr/bin/env python3
"""
Quick demonstration of TOPSIS implementation
"""

import subprocess
import sys

def run_command(description, command):
    """Run a command and display results"""
    print(f"\n{'='*70}")
    print(f"🔹 {description}")
    print(f"{'='*70}")
    print(f"Command: {command}\n")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    print()

def main():
    print("""
╔══════════════════════════════════════════════════════════════════╗
║         TOPSIS IMPLEMENTATION - DEMONSTRATION                     ║
╚══════════════════════════════════════════════════════════════════╝
    """)
    
    # Demo 1: Successful execution
    run_command(
        "Demo 1: Valid TOPSIS Execution",
        "python3 topsis.py data.csv '1,1,1,2' '+,+,-,+' demo-output.csv"
    )
    
    print("📊 Output file 'demo-output.csv' has been created!")
    print("View the results with: cat demo-output.csv\n")
    
    # Show the results
    print("="*70)
    print("📈 RESULTS PREVIEW:")
    print("="*70)
    subprocess.run("head -n 5 demo-output.csv", shell=True)
    print("...")
    print()
    
    # Demo 2: Error handling examples
    print("\n" + "="*70)
    print("🔍 ERROR HANDLING DEMONSTRATIONS")
    print("="*70)
    
    demos = [
        ("Missing parameters", "python3 topsis.py data.csv"),
        ("File not found", "python3 topsis.py missing.csv '1,1' '+,-' out.csv"),
        ("Invalid impacts", "python3 topsis.py data.csv '1,1,1,2' '+,x,-,+' out.csv"),
        ("Mismatched dimensions", "python3 topsis.py data.csv '1,1' '+,+,-,+' out.csv"),
    ]
    
    for desc, cmd in demos:
        print(f"\n❌ {desc}:")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        print(f"   {result.stdout.strip() or result.stderr.strip()}")
    
    print("\n" + "="*70)
    print("✅ All demonstrations completed!")
    print("="*70)
    print("""
📚 Next Steps:
   1. Check README.md for detailed documentation
   2. See EXAMPLES.md for more usage examples
   3. Run 'bash test_all.sh' for complete test suite
   4. Modify data.csv with your own data

🎯 Your TOPSIS implementation is ready to use!
    """)

if __name__ == "__main__":
    main()
