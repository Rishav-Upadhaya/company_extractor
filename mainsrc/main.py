from mainsrc.agents.company_agent import company_agent

if __name__ == "__main__":    
    print("🚀 Starting company extraction process...")
    result = company_agent()
    print(f"\n🎉 Final Result: {result}")
    
    # Show the first few lines of the output file
    try:
        with open("company_info.csv", "r", encoding="utf-8") as f:
            lines = f.readlines()
            print(f"\n📋 Generated CSV preview (first 10 lines):")
            for i, line in enumerate(lines[:10]):
                print(f"{i+1}: {line.strip()}")
            if len(lines) > 10:
                print(f"... and {len(lines)-10} more lines")
    except FileNotFoundError:
        print("❌ CSV file was not created")