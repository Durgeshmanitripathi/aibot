# app.py - Flask Backend
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Cybersecurity knowledge base
knowledge_base = {
   
    "hi": "Hello! How can I assist you with cybersecurity today?",
    "hello": "Hi! I'm here to help with any cybersecurity questions or concerns you may have.",

    "password": "Strong passwords should be at least 12 characters long, use a mix of uppercase, lowercase, numbers, and special characters. Consider using a password manager to generate and store unique passwords for each account.",
    
    "phishing": "Phishing attacks try to trick you into revealing sensitive information. Always verify the sender's email address, don't click suspicious links, and never provide personal information in response to an unexpected request.",
    
    "vpn": "A Virtual Private Network (VPN) encrypts your internet connection, protecting your data from interception. Use a VPN when connecting to public Wi-Fi networks to enhance your security.",
    
    "firewall": "Firewalls monitor and control incoming and outgoing network traffic. They act as a barrier between your device and potential threats. Make sure your firewall is enabled on all devices.",
    
    "encryption": "Encryption converts data into a code to prevent unauthorized access. Use end-to-end encrypted messaging apps and ensure websites use HTTPS before entering sensitive information.",
    
    "mfa": "Multi-Factor Authentication (MFA) adds an extra layer of security by requiring multiple forms of verification. Enable MFA whenever possible, especially for email, banking, and social media accounts.",
    
    "2fa": "Two-Factor Authentication (2FA) requires something you know (password) and something you have (like a mobile device). This significantly improves security even if your password is compromised.",
    
    "updates": "Software updates often contain security patches for known vulnerabilities. Keep your operating system, applications, and devices updated to protect against security threats.",
    
    "backup": "Regular backups help you recover from ransomware attacks or data loss. Follow the 3-2-1 rule: 3 copies of data, on 2 different media types, with 1 copy offsite.",
    
    "malware": "Malware includes viruses, spyware, and ransomware. Protect yourself by using reputable antivirus software, avoiding suspicious downloads, and keeping software updated.",
    
    "ransomware": "Ransomware encrypts your files and demands payment for decryption. Protect yourself with regular backups, security software, and by avoiding suspicious links and downloads.",
    
    "social engineering": "Social engineering manipulates people into divulging confidential information. Be skeptical of unexpected communications and verify identities through official channels.",
    
    "public wifi": "Public Wi-Fi networks are often unsecured. Avoid accessing sensitive information, use a VPN, disable file sharing, and verify network names before connecting.",
    
    "data breach": "If affected by a data breach, change passwords immediately, monitor accounts for suspicious activity, and consider freezing your credit if personal information was exposed.",
    
    "antivirus": "Antivirus software detects and removes malicious software. Keep it updated, run regular scans, and choose reputable security solutions for comprehensive protection.",
    
    "hacking": "Protect against hacking by using strong, unique passwords, enabling two-factor authentication, keeping systems updated, and being cautious about what information you share online.",
    
    "ddos": "Distributed Denial of Service (DDoS) attacks overwhelm websites with traffic. Organizations should implement traffic filtering, use CDNs, and have incident response plans ready.",
    
    "zero day": "Zero-day vulnerabilities are unknown security flaws without patches. Protect yourself by using security software with heuristic detection and keeping all systems updated.",
    
    "privacy": "Protect your privacy online by reviewing app permissions, using privacy-focused browsers, checking social media privacy settings, and being mindful of what you share."
}

# List of cybersecurity-related keywords
security_keywords = [
    "security", "cyber", "hack", "breach", "password", "phishing", "malware", 
    "virus", "encryption", "firewall", "vpn", "authentication", "mfa", "2fa",
    "backup", "ransomware", "data", "privacy", "protection", "secure", "threat",
    "vulnerability", "patch", "network", "attack", "defend", "safe", "risk",
    "encryption", "decrypt", "social engineering", "public wifi", "antivirus",
    "ddos", "zero day", "exploit", "authentication", "authorization", "identity","hi","hello"
]

def is_security_related(query):
    """Check if query is related to cybersecurity"""
    query_lower = query.lower()
    return any(keyword in query_lower for keyword in security_keywords)

def get_response(query):
    """Generate response based on query"""
    if not query or query.strip() == "":
        return "Please enter a cybersecurity question."
    
    if not is_security_related(query):
        return "Data not found. I only provide information on cybersecurity topics."
    
    # Check for exact matches in knowledge base
    query_lower = query.lower()
    for key, value in knowledge_base.items():
        if key in query_lower:
            return value
    
    # If no exact match, provide general guidance
    return "I can provide cybersecurity advice on topics like passwords, phishing, malware, encryption, and more. Please specify what security topic you're interested in."

@app.route('/')
def home():
    """Render the home page"""
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def process_query():
    """Process user query and return response"""
    data = request.get_json()
    query = data.get('message', '')
    response = get_response(query)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)