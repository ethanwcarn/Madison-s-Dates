"""Quick script to test database connection and setup"""
import psycopg2
from config import DATABASE_URL

try:
    print("Testing database connection...")
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    
    # Check if tables exist
    cur.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
        AND table_name IN ('users', 'dates', 'photos')
    """)
    
    tables = [row[0] for row in cur.fetchall()]
    
    if len(tables) == 3:
        print("OK: All tables exist!")
        print(f"  Found tables: {', '.join(tables)}")
    else:
        print("WARNING: Some tables are missing!")
        print(f"  Found: {tables}")
        print("  Expected: users, dates, photos")
        print("\n  Please run the SQL from database/schema.sql in your Supabase SQL Editor")
    
    cur.close()
    conn.close()
    print("\nOK: Database connection successful!")
    
except psycopg2.OperationalError as e:
    print(f"ERROR: Database connection failed: {e}")
    print("\nPossible issues:")
    print("  1. Database schema not set up yet")
    print("  2. Connection string incorrect")
    print("  3. Network/firewall blocking connection")
    print("\nTo fix:")
    print("  1. Go to Supabase SQL Editor")
    print("  2. Run the SQL from database/schema.sql")
except Exception as e:
    print(f"ERROR: {e}")

