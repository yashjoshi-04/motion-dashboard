import hashlib

def generate_password_hash(password):
    """Generate SHA256 hash for your password"""
    return hashlib.sha256(password.encode()).hexdigest()

def main():
    print("🔐 VC Dashboard Password Setup")
    print("=" * 40)
    
    # Get password from user
    password = input("Enter your desired dashboard password:")
    
    if len(password) < 4:
        print("⚠️  Warning: Password should be at least 4 characters long")
    
    # Generate hash
    password_hash = generate_password_hash(password)
    
    print(f"\n✅ Password hash generated!")
    print(f"🔑 Your password hash: {password_hash}")
    
    print(f"\n📝 Next Steps:")
    print(f"1. Open Dashboard.py")
    print(f"2. Find the line with the long hash")
    print(f"3. Replace it with: {password_hash}")
    print(f"4. Save the file")
    print(f"5. Restart your dashboard")
    
    print(f"\n🌐 Your team will use password: {password}")

if __name__ == "__main__":
    main()
    
    
    249e59e08bcf193668c99e98ada726eae35de7b0b45afe7f243d63367c95ca7e
