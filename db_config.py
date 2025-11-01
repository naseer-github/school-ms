import mysql.connector

def get_db_connection():
    """Establish and return a database connection."""
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='school_ms'
    )
    return connection


def main():
    """Test database connection."""
    try:
        conn = get_db_connection()
        print("Database connected successfully!")

        cursor = conn.cursor()
        cursor.execute("SHOW TABLES;")

        print("\nAvailable tables:")
        for (table_name,) in cursor.fetchall():
            print(f"- {table_name}")

    except Exception as e:
        print("Connection failed:", e)

    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()
            print("Connection closed.")


# Run only when this script is executed directly
if __name__ == "__main__":
    main()
