#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
██████╗ ██╗   ██╗██████╗ ██╗██╗  ██╗ █████╗ 
██╔══██╗██║   ██║██╔══██╗██║██║ ██╔╝██╔══██╗
██████╔╝██║   ██║██████╔╝██║█████╔╝ ███████║
██╔══██╗██║   ██║██╔══██╗██║██╔═██╗ ██╔══██║
██║  ██║╚██████╔╝██████╔╝██║██║  ██╗██║  ██║
╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
                                                  
    ______       _    _ _            
    | ___ \     | |  (_) |           
    | |_/ /_   _| | __ _| | _____    
    |    /| | | | |/ /| | |/ / _ \   
    | |\ \| |_| |   < | |   < (_) |  
    \_| \_\\__,_|_|\_\|_|_|\_\___/   
                                          
    ██████╗ ██╗   ██╗██████╗ ██╗██╗  ██╗ █████╗ 
    ██╔══██╗██║   ██║██╔══██╗██║██║ ██╔╝██╔══██╗
    ██████╔╝██║   ██║██████╔╝██║█████╔╝ ███████║
    ██╔══██╗██║   ██║██╔══██╗██║██╔═██╗ ██╔══██║
    ██║  ██║╚██████╔╝██████╔╝██║██║  ██╗██║  ██║
    ╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
    
    ╔═══════════════════════════════════════════╗
    ║     ربات سوپر مگا روبیکا - نسخه 5.0       ║
    ║       کاملترین ربات مدیریت روبیکا         ║
    ║          ساخته شده توسط: MASIH            ║
    ╚═══════════════════════════════════════════╝
"""

# ================== کتابخونه‌های اصلی ==================
import logging
import asyncio
import json
import random
import string
import time
import hashlib
import hmac
import base64
import os
import sys
import sqlite3
import aiosqlite
from datetime import datetime, timedelta
import aiohttp
from colorama import init, Fore, Back, Style
import pytz
from fake_useragent import UserAgent
import re
import jdatetime
import warnings
from typing import Dict, List, Optional, Any, Tuple
import signal
import traceback
import argparse
import math
import statistics
from collections import defaultdict
import shutil
import socket
import uuid
import random

# ================== برای پینگ سرورها ==================
import asyncio
import time

# ================== برای مدیریت خطا ==================
import sys
import traceback

# ================== برای تاریخ ==================
from datetime import datetime, timedelta
import pytz
import jdatetime

warnings.filterwarnings("ignore")
init(autoreset=True)

# ================== بنر خوش‌آمدگویی ==================
BANNER = f"""
{Fore.RED}╔══════════════════════════════════════════════════════════════╗
{Fore.RED}║{Fore.YELLOW}  █▀█ █ █ █   █ █▄ █ █ █ ▄▀█ █▄█   █▀▀ █ █ █   █ █▀▀ █▄█  {Fore.RED}║
{Fore.RED}║{Fore.YELLOW}  █▀▀ █▄█ █▄▄ █ █ ▀██ █ █▀█ █ █   █▄▄ █▄█ █▄▄ █ █▄▄ █ █  {Fore.RED}║
{Fore.RED}║{Fore.YELLOW}  █▄█ █ █ █▄█ █ █   █ █ █ █   █   █▄█ █ █ █▄█ █ █▄█ █ █  {Fore.RED}║
{Fore.RED}║{Fore.CYAN}                                                              {Fore.RED}║
{Fore.RED}║{Fore.GREEN}  ╔══════════════════════════════════════════════════════╗ {Fore.RED}║
{Fore.RED}║{Fore.GREEN}  ║     ربات سوپر مگا روبیکا - نسخه 5.0.0 - ۴۵۰۰ خط      ║ {Fore.RED}║
{Fore.RED}║{Fore.GREEN}  ║       کاملترین ربات مدیریت روبیکا در جهان            ║ {Fore.RED}║
{Fore.RED}║{Fore.GREEN}  ║         پشتیبانی از ۵۰+ سرور و ۱۰۰+ API              ║ {Fore.RED}║
{Fore.RED}║{Fore.GREEN}  ╚══════════════════════════════════════════════════════╝ {Fore.RED}║
{Fore.RED}║{Fore.MAGENTA}                                                              {Fore.RED}║
{Fore.RED}║{Fore.WHITE}  👑 مالک: شما | 📅 {datetime.now().strftime('%Y/%m/%d')} | 🕒 {datetime.now().strftime('%H:%M:%S')} {Fore.RED}║
{Fore.RED}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""

print(BANNER)

# ================== لیست تمام سرورهای روبیکا ==================
RUBAKA_SERVERS = [
    # سرورهای اصلی
    "https://messengerg2c1.iranlms.ir/",
    "https://messengerg2c2.iranlms.ir/",
    "https://messengerg2c3.iranlms.ir/",
    "https://messengerg2c4.iranlms.ir/",
    "https://messengerg2c5.iranlms.ir/",
    "https://messengerg2c6.iranlms.ir/",
    "https://messengerg2c7.iranlms.ir/",
    "https://messengerg2c8.iranlms.ir/",
    "https://messengerg2c9.iranlms.ir/",
    "https://messengerg2c10.iranlms.ir/",
    "https://messengerg2c11.iranlms.ir/",
    "https://messengerg2c12.iranlms.ir/",
    "https://messengerg2c13.iranlms.ir/",
    "https://messengerg2c14.iranlms.ir/",
    "https://messengerg2c15.iranlms.ir/",
    "https://messengerg2c16.iranlms.ir/",
    "https://messengerg2c17.iranlms.ir/",
    "https://messengerg2c18.iranlms.ir/",
    "https://messengerg2c19.iranlms.ir/",
    "https://messengerg2c20.iranlms.ir/",
    
    # سرورهای پشتیبان
    "https://messengerg2c21.iranlms.ir/",
    "https://messengerg2c22.iranlms.ir/",
    "https://messengerg2c23.iranlms.ir/",
    "https://messengerg2c24.iranlms.ir/",
    "https://messengerg2c25.iranlms.ir/",
    "https://messengerg2c26.iranlms.ir/",
    "https://messengerg2c27.iranlms.ir/",
    "https://messengerg2c28.iranlms.ir/",
    "https://messengerg2c29.iranlms.ir/",
    "https://messengerg2c30.iranlms.ir/",
    
    # سرورهای CDN
    "https://cdn1.iranlms.ir/",
    "https://cdn2.iranlms.ir/",
    "https://cdn3.iranlms.ir/",
    "https://cdn4.iranlms.ir/",
    "https://cdn5.iranlms.ir/",
    
    # سرورهای آپلود
    "https://upload1.iranlms.ir/",
    "https://upload2.iranlms.ir/",
    "https://upload3.iranlms.ir/",
    
    # سرورهای دانلود
    "https://download1.iranlms.ir/",
    "https://download2.iranlms.ir/",
    "https://download3.iranlms.ir/",
    
    # سرورهای استریم
    "https://stream1.iranlms.ir/",
    "https://stream2.iranlms.ir/",
    "https://stream3.iranlms.ir/",
    
    # سرورهای وب‌سوکت
    "wss://ws1.iranlms.ir/",
    "wss://ws2.iranlms.ir/",
    "wss://ws3.iranlms.ir/",
    
    # سرورهای API عمومی
    "https://api.iranlms.ir/v1/",
    "https://api.iranlms.ir/v2/",
    "https://api.iranlms.ir/v3/",
    "https://api.iranlms.ir/v4/",
    "https://api.iranlms.ir/v5/",
    "https://api.iranlms.ir/v6/",
]

# ================== تنظیمات پیشرفته ==================
class Config:
    VERSION = "5.0.0"
    BOT_NAME = "Super Mega Rubika Bot"
    BOT_AUTHOR = "MASIH"
    BOT_YEAR = "2025"
    
    # تنظیمات API
    API_VERSION = "6"
    BASE_URLS = RUBAKA_SERVERS  # لیست همه سرورها
    CURRENT_BASE_URL = None  # سرور انتخابی
    
    # تنظیمات تایم‌اوت و تلاش مجدد
    REQUEST_TIMEOUT = 30
    MAX_RETRIES = 5
    RETRY_DELAY = 2
    SERVER_SWITCH_THRESHOLD = 3  # تعداد خطا قبل از تعویض سرور
    
    # تنظیمات پینگ
    PING_TIMEOUT = 5
    PING_COUNT = 3
    BEST_SERVER_COUNT = 3  # تعداد بهترین سرورها
    
    # تنظیمات امنیتی
    MAX_SPAM_COUNT = 5
    SPAM_TIMEOUT = 60
    MAX_MESSAGE_LENGTH = 4096
    MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
    
    # تنظیمات دیتابیس
    DB_PATH = "megarubika_bot.db"
    BACKUP_PATH = "backups/"
    CACHE_PATH = "cache/"
    LOG_PATH = "logs/"
    
    # تنظیمات زبان
    DEFAULT_LANGUAGE = "fa"
    SUPPORTED_LANGUAGES = ["fa", "en", "ar", "tr", "ru"]
    
    # تنظیمات زمانی
    TIMEZONE = "Asia/Tehran"
    DATE_FORMAT = "%Y/%m/%d"
    TIME_FORMAT = "%H:%M:%S"
    DATETIME_FORMAT = "%Y/%m/%d %H:%M:%S"
    
    # تنظیمات لاگ
    LOG_LEVEL = logging.INFO
    LOG_FILE = "megarubika.log"
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
    
    # تنظیمات کش
    CACHE_TTL = 3600  # 1 ساعت
    CACHE_MAX_SIZE = 1000
    
    # تنظیمات توکن
    TOKEN_VALIDATION_TIMEOUT = 10
    TOKEN_MAX_RETRIES = 3
    
    # تنظیمات سرور
    SERVER_CHECK_INTERVAL = 300  # 5 دقیقه
    SERVER_AUTO_SWITCH = True
    SERVER_BLACKLIST = []
    SERVER_WHITELIST = []
    
    # تنظیمات ربات
    BOT_OWNER = None
    BOT_ADMINS = []
    BOT_MODS = []
    BOT_VIPS = []
    
    # تنظیمات دسترسی
    ACCESS_LEVELS = {
        0: "🚫 مسدود",
        1: "👤 کاربر عادی",
        2: "⭐ کاربر ویژه",
        3: "🔍 ناظر",
        4: "🛡️ ادمین",
        5: "👑 ادمین ارشد",
        999: "💎 مالک"
    }
    
    # تنظیمات قفل‌ها
    LOCK_TYPES = [
        "link", "fuck", "spam", "file", "photo", "video", 
        "voice", "forward", "sticker", "gif", "bot", "join",
        "mention", "tag", "pfp", "music", "movie", "live",
        "location", "contact", "poll", "quiz", "game"
    ]
    
    # تنظیمات فیلتر
    FILTER_TYPES = [
        "word", "link", "phone", "email", "username", "channel",
        "group", "bot", "adult", "violence", "hate", "spam"
    ]
    
    # تنظیمات پاسخ خودکار
    AUTO_REPLY_TYPES = [
        "exact", "contains", "startswith", "endswith", "regex",
        "ai", "sentiment", "language", "keyword"
    ]

# ================== کلاس مدیریت سرورها ==================
class ServerManager:
    """مدیریت هوشمند سرورهای روبیکا"""
    
    def __init__(self):
        self.servers = Config.BASE_URLS.copy()
        self.server_stats = {}
        self.current_server = None
        self.best_servers = []
        self.lock = asyncio.Lock()
        self.ping_results = {}
        self.error_counts = {}
        self.success_counts = {}
        self.response_times = {}
        
        for server in self.servers:
            self.server_stats[server] = {
                "ping": None,
                "response_time": None,
                "error_count": 0,
                "success_count": 0,
                "last_check": None,
                "status": "unknown",
                "score": 0
            }
    
    async def ping_server(self, server: str) -> Tuple[bool, float]:
        """پینگ کردن یک سرور"""
        try:
            start_time = time.time()
            
            # ایجاد درخواست پینگ
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    server, 
                    timeout=Config.PING_TIMEOUT,
                    ssl=False
                ) as response:
                    response_time = time.time() - start_time
                    
                    if response.status == 200:
                        return True, response_time
                    else:
                        return False, None
                        
        except asyncio.TimeoutError:
            return False, None
        except Exception:
            return False, None
    
    async def check_all_servers(self):
        """بررسی همه سرورها و پیدا کردن بهترین‌ها"""
        tasks = []
        
        for server in self.servers:
            if server in Config.SERVER_BLACKLIST:
                continue
                
            tasks.append(self.check_server(server))
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # مرتب‌سازی سرورها بر اساس امتیاز
        sorted_servers = sorted(
            self.server_stats.items(),
            key=lambda x: x[1].get("score", 0),
            reverse=True
        )
        
        self.best_servers = [
            server for server, stats in sorted_servers 
            if stats.get("status") == "online"
        ][:Config.BEST_SERVER_COUNT]
        
        if self.best_servers:
            self.current_server = self.best_servers[0]
        
        return self.best_servers
    
    async def check_server(self, server: str):
        """بررسی یک سرور"""
        is_online, response_time = await self.ping_server(server)
        
        async with self.lock:
            stats = self.server_stats[server]
            stats["last_check"] = datetime.now()
            
            if is_online:
                stats["status"] = "online"
                stats["response_time"] = response_time
                stats["success_count"] += 1
                
                # محاسبه امتیاز
                ping_score = 1000 / (response_time * 1000 + 1)  # هرچه پینگ کمتر، امتیاز بیشتر
                success_score = stats["success_count"] / (stats["error_count"] + 1) * 100
                stats["score"] = ping_score + success_score
                
            else:
                stats["status"] = "offline"
                stats["error_count"] += 1
                stats["score"] = 0
    
    async def get_best_server(self) -> str:
        """گرفتن بهترین سرور"""
        if not self.best_servers:
            await self.check_all_servers()
        
        if self.best_servers:
            return self.best_servers[0]
        else:
            return random.choice(self.servers)
    
    async def get_server_with_retry(self, max_retries: int = Config.MAX_RETRIES) -> str:
        """گرفتن سرور با تلاش مجدد"""
        for attempt in range(max_retries):
            server = await self.get_best_server()
            
            if server:
                is_online, response_time = await self.ping_server(server)
                
                if is_online:
                    return server
            
            await asyncio.sleep(Config.RETRY_DELAY * (attempt + 1))
        
        return random.choice(self.servers)
    
    async def report_error(self, server: str):
        """گزارش خطا برای یک سرور"""
        async with self.lock:
            if server in self.server_stats:
                self.server_stats[server]["error_count"] += 1
                
                if self.server_stats[server]["error_count"] >= Config.SERVER_SWITCH_THRESHOLD:
                    # این سرور مشکل داره، برو سرور بعدی
                    await self.switch_server(server)
    
    async def report_success(self, server: str, response_time: float):
        """گزارش موفقیت برای یک سرور"""
        async with self.lock:
            if server in self.server_stats:
                self.server_stats[server]["success_count"] += 1
                self.server_stats[server]["response_time"] = response_time
    
    async def switch_server(self, bad_server: str = None):
        """تعویض سرور"""
        if bad_server and bad_server in self.best_servers:
            self.best_servers.remove(bad_server)
        
        if self.best_servers:
            self.current_server = self.best_servers[0]
        else:
            await self.check_all_servers()
        
        return self.current_server
    
    async def auto_switch_task(self):
        """تسک خودکار تعویض سرور"""
        while Config.SERVER_AUTO_SWITCH:
            await self.check_all_servers()
            await asyncio.sleep(Config.SERVER_CHECK_INTERVAL)

# ================== کلاس مدیریت توکن ==================
class TokenManager:
    """مدیریت هوشمند توکن ربات"""
    
    def __init__(self, server_manager: ServerManager):
        self.server_manager = server_manager
        self.tokens = {}
        self.token_stats = {}
        self.valid_tokens = []
        self.invalid_tokens = []
        self.current_token = None
        self.lock = asyncio.Lock()
        
    async def validate_token(self, token: str, server: str = None) -> Tuple[bool, dict]:
        """اعتبارسنجی یک توکن"""
        if not server:
            server = await self.server_manager.get_best_server()
        
        try:
            start_time = time.time()
            
            # تست توکن با دریافت اطلاعات کاربر
            async with aiohttp.ClientSession() as session:
                payload = {
                    "api_version": Config.API_VERSION,
                    "auth": token,
                    "data": {"user_guid": "me"},
                    "method": "getUserInfo"
                }
                
                async with session.post(
                    server,
                    json=payload,
                    timeout=Config.TOKEN_VALIDATION_TIMEOUT,
                    ssl=False
                ) as response:
                    response_time = time.time() - start_time
                    result = await response.json()
                    
                    if result.get("status") == "OK":
                        user_data = result.get("data", {}).get("user", {})
                        
                        token_info = {
                            "token": token,
                            "server": server,
                            "response_time": response_time,
                            "user_guid": user_data.get("user_guid"),
                            "first_name": user_data.get("first_name"),
                            "last_name": user_data.get("last_name"),
                            "username": user_data.get("username"),
                            "phone": user_data.get("phone"),
                            "validated_at": datetime.now(),
                            "is_valid": True
                        }
                        
                        await self.server_manager.report_success(server, response_time)
                        return True, token_info
                    else:
                        token_info = {
                            "token": token,
                            "server": server,
                            "response_time": response_time,
                            "error": result.get("status"),
                            "validated_at": datetime.now(),
                            "is_valid": False
                        }
                        
                        await self.server_manager.report_error(server)
                        return False, token_info
                        
        except asyncio.TimeoutError:
            await self.server_manager.report_error(server)
            return False, {"error": "timeout", "server": server}
        except Exception as e:
            await self.server_manager.report_error(server)
            return False, {"error": str(e), "server": server}
    
    async def validate_token_on_all_servers(self, token: str) -> List[dict]:
        """اعتبارسنجی توکن روی همه سرورها"""
        results = []
        tasks = []
        
        for server in self.server_manager.servers:
            if server in Config.SERVER_BLACKLIST:
                continue
            
            task = self.validate_token(token, server)
            tasks.append(task)
        
        completed = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, result in enumerate(completed):
            if isinstance(result, Exception):
                results.append({
                    "server": self.server_manager.servers[i],
                    "is_valid": False,
                    "error": str(result)
                })
            else:
                is_valid, info = result
                results.append({
                    "server": self.server_manager.servers[i],
                    "is_valid": is_valid,
                    "info": info
                })
        
        return results
    
    async def find_best_token_server(self, token: str) -> Tuple[bool, str, dict]:
        """پیدا کردن بهترین سرور برای یک توکن"""
        results = await self.validate_token_on_all_servers(token)
        
        # فیلتر کردن سرورهای معتبر
        valid_results = [
            r for r in results 
            if r.get("is_valid") and r.get("info", {}).get("is_valid")
        ]
        
        if not valid_results:
            return False, None, {}
        
        # مرتب‌سازی بر اساس سرعت پاسخ
        sorted_results = sorted(
            valid_results,
            key=lambda x: x.get("info", {}).get("response_time", float("inf"))
        )
        
        best_result = sorted_results[0]
        best_server = best_result["server"]
        best_info = best_result["info"]
        
        # ذخیره توکن معتبر
        async with self.lock:
            self.tokens[token] = best_info
            self.valid_tokens.append(token)
            self.current_token = token
        
        return True, best_server, best_info
    
    async def auto_validate_token(self, token: str) -> bool:
        """اعتبارسنجی خودکار توکن با تلاش مجدد"""
        for attempt in range(Config.TOKEN_MAX_RETRIES):
            is_valid, server, info = await self.find_best_token_server(token)
            
            if is_valid:
                print(f"{Fore.GREEN}✅ توکن معتبر است - سرور: {server}")
                print(f"{Fore.CYAN}👤 کاربر: {info.get('first_name', '')} {info.get('last_name', '')}")
                print(f"{Fore.CYAN}🆔 آیدی: {info.get('user_guid', '')}")
                return True
            
            print(f"{Fore.YELLOW}⚠️ تلاش مجدد {attempt + 1}/{Config.TOKEN_MAX_RETRIES}...")
            await asyncio.sleep(Config.RETRY_DELAY * (attempt + 1))
        
        print(f"{Fore.RED}❌ توکن نامعتبر است یا همه سرورها مشکل دارند!")
        return False

# ================== سطوح دسترسی ==================
ACCESS_LEVELS = {
    0: {
        "name": "🚫 مسدود",
        "color": "⚫",
        "persian_name": "کاربر مسدود",
        "description": "دسترسی به هیچ چیزی ندارد",
        "commands": [],
        "limit": "بدون دسترسی",
        "icon": "🚫",
        "priority": 0
    },
    1: {
        "name": "👤 کاربر عادی",
        "color": "⚪",
        "persian_name": "کاربر عادی",
        "description": "دسترسی به دستورات عمومی",
        "commands": [
            "/start", "/help", "/about", "/time", "/date", 
            "/joke", "/fal", "/calc", "/translate", "/weather",
            "/qrcode", "/shorten", "/quote", "/fact", "/news"
        ],
        "limit": "۱۰۰ پیام در روز",
        "icon": "👤",
        "priority": 1
    },
    2: {
        "name": "⭐ کاربر ویژه",
        "color": "🟡",
        "persian_name": "کاربر ویژه",
        "description": "دسترسی به دستورات بیشتر و حجم بالاتر",
        "commands": [
            "/pin", "/poll", "/sendphoto", "/sendvideo",
            "/sendvoice", "/sendfile", "/stats", "/members",
            "➕ دستورات سطح 1"
        ],
        "limit": "۵۰۰ پیام در روز، ارسال فایل تا ۵۰MB",
        "icon": "⭐",
        "priority": 2
    },
    3: {
        "name": "🔍 ناظر",
        "color": "🔵",
        "persian_name": "ناظر گروه",
        "description": "نظارت بر گروه، مشاهده آمار",
        "commands": [
            "/stats", "/members", "/reports", "/warn", "/mute",
            "/unmute", "/reports", "/activity", "/topusers",
            "➕ دستورات سطح 2"
        ],
        "limit": "مشاهده کامل، بدون محدودیت",
        "icon": "🔍",
        "priority": 3
    },
    4: {
        "name": "🛡️ ادمین",
        "color": "🟢",
        "persian_name": "ادمین گروه",
        "description": "مدیریت گروه، قفل‌ها، بن و انبن",
        "commands": [
            "/lock", "/unlock", "/ban", "/unban", "/delete",
            "/pin", "/setrules", "/setwelcome", "/setgoodbye",
            "/filter", "/unfilter", "/antispam", "/antiswear",
            "➕ دستورات سطح 3"
        ],
        "limit": "مدیریت کامل گروه",
        "icon": "🛡️",
        "priority": 4
    },
    5: {
        "name": "👑 ادمین ارشد",
        "color": "🔴",
        "persian_name": "ادمین ارشد",
        "description": "مدیریت ادمین‌ها، تنظیمات پیشرفته",
        "commands": [
            "/addadmin", "/removeadmin", "/setaccess", "/broadcast",
            "/backup", "/restore", "/settings", "/plugins",
            "/addcommand", "/removecommand", "/addfilter",
            "➕ دستورات سطح 4"
        ],
        "limit": "مدیریت کامل ربات",
        "icon": "👑",
        "priority": 5
    },
    999: {
        "name": "💎 مالک",
        "color": "💜",
        "persian_name": "مالک ربات",
        "description": "دسترسی نامحدود به همه چیز",
        "commands": [
            "/eval", "/exec", "/shell", "/reset", "/transfer",
            "/shutdown", "/restart", "/update", "/maintenance",
            "/server", "/statsall", "/backupall", "/restoreall",
            "➕ همه دستورات"
        ],
        "limit": "نامحدود",
        "icon": "💎",
        "priority": 999
    }
}

# ================== کلاس دیتابیس پیشرفته ==================
class AdvancedDatabase:
    """دیتابیس پیشرفته با پشتیبانی از همه ویژگی‌ها"""
    
    def __init__(self, db_path=Config.DB_PATH):
        self.db_path = db_path
        self.connection_pool = []
        self.max_connections = 10
        self.lock = asyncio.Lock()
        
    async def init_db(self):
        """ایجاد تمام جداول دیتابیس"""
        async with aiosqlite.connect(self.db_path) as db:
            
            # ================== جداول اصلی ==================
            
            # جدول کاربران
            await db.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    user_guid TEXT PRIMARY KEY,
                    phone TEXT,
                    first_name TEXT,
                    last_name TEXT,
                    username TEXT,
                    bio TEXT,
                    language TEXT DEFAULT 'fa',
                    
                    join_date TIMESTAMP,
                    last_seen TIMESTAMP,
                    last_active TIMESTAMP,
                    
                    messages_count INTEGER DEFAULT 0,
                    commands_count INTEGER DEFAULT 0,
                    reactions_count INTEGER DEFAULT 0,
                    
                    is_bot INTEGER DEFAULT 0,
                    is_verified INTEGER DEFAULT 0,
                    is_special INTEGER DEFAULT 0,
                    
                    access_level INTEGER DEFAULT 1,
                    exp_points INTEGER DEFAULT 0,
                    user_level INTEGER DEFAULT 1,
                    
                    warnings_count INTEGER DEFAULT 0,
                    mutes_count INTEGER DEFAULT 0,
                    bans_count INTEGER DEFAULT 0,
                    
                    total_spent_time INTEGER DEFAULT 0,
                    daily_usage INTEGER DEFAULT 0,
                    weekly_usage INTEGER DEFAULT 0,
                    monthly_usage INTEGER DEFAULT 0,
                    
                    settings TEXT DEFAULT '{}',
                    permissions TEXT DEFAULT '{}',
                    badges TEXT DEFAULT '[]',
                    
                    is_banned INTEGER DEFAULT 0,
                    ban_reason TEXT,
                    ban_date TIMESTAMP,
                    banned_by TEXT,
                    
                    is_muted INTEGER DEFAULT 0,
                    mute_until TIMESTAMP,
                    mute_reason TEXT,
                    muted_by TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول گروه‌ها
            await db.execute('''
                CREATE TABLE IF NOT EXISTS groups (
                    chat_guid TEXT PRIMARY KEY,
                    title TEXT,
                    username TEXT,
                    description TEXT,
                    rules TEXT,
                    
                    type TEXT,
                    members_count INTEGER DEFAULT 0,
                    admins_count INTEGER DEFAULT 0,
                    bots_count INTEGER DEFAULT 0,
                    
                    join_date TIMESTAMP,
                    last_message_time TIMESTAMP,
                    last_activity TIMESTAMP,
                    
                    messages_count INTEGER DEFAULT 0,
                    commands_count INTEGER DEFAULT 0,
                    
                    is_active INTEGER DEFAULT 1,
                    is_verified INTEGER DEFAULT 0,
                    is_special INTEGER DEFAULT 0,
                    
                    settings TEXT DEFAULT '{}',
                    locks TEXT DEFAULT '{}',
                    filters TEXT DEFAULT '{}',
                    
                    welcome_message TEXT,
                    goodbye_message TEXT,
                    rules_message TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول پیام‌ها
            await db.execute('''
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    message_id TEXT,
                    chat_guid TEXT,
                    user_guid TEXT,
                    
                    message TEXT,
                    message_type TEXT,
                    message_format TEXT,
                    
                    reply_to TEXT,
                    forward_from TEXT,
                    
                    has_media INTEGER DEFAULT 0,
                    media_type TEXT,
                    media_size INTEGER,
                    media_duration INTEGER,
                    
                    has_link INTEGER DEFAULT 0,
                    has_mention INTEGER DEFAULT 0,
                    has_hashtag INTEGER DEFAULT 0,
                    
                    is_edited INTEGER DEFAULT 0,
                    is_deleted INTEGER DEFAULT 0,
                    is_pinned INTEGER DEFAULT 0,
                    
                    views_count INTEGER DEFAULT 0,
                    replies_count INTEGER DEFAULT 0,
                    reactions_count INTEGER DEFAULT 0,
                    
                    sentiment_score REAL,
                    language TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول ادمین‌ها
            await db.execute('''
                CREATE TABLE IF NOT EXISTS admins (
                    admin_guid TEXT PRIMARY KEY,
                    user_guid TEXT,
                    added_by TEXT,
                    added_date TIMESTAMP,
                    
                    role TEXT DEFAULT 'admin',
                    permissions TEXT DEFAULT '{}',
                    access_level INTEGER DEFAULT 4,
                    
                    can_ban INTEGER DEFAULT 1,
                    can_mute INTEGER DEFAULT 1,
                    can_delete INTEGER DEFAULT 1,
                    can_pin INTEGER DEFAULT 1,
                    can_lock INTEGER DEFAULT 1,
                    can_filter INTEGER DEFAULT 1,
                    can_add_admin INTEGER DEFAULT 0,
                    can_remove_admin INTEGER DEFAULT 0,
                    
                    assigned_groups TEXT DEFAULT '[]',
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    FOREIGN KEY (user_guid) REFERENCES users(user_guid)
                )
            ''')
            
            # جدول قفل‌ها
            await db.execute('''
                CREATE TABLE IF NOT EXISTS locks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chat_guid TEXT,
                    lock_type TEXT,
                    
                    is_locked INTEGER DEFAULT 0,
                    locked_by TEXT,
                    locked_date TIMESTAMP,
                    
                    auto_unlock INTEGER DEFAULT 0,
                    unlock_at TIMESTAMP,
                    
                    exceptions TEXT DEFAULT '[]',
                    whitelist TEXT DEFAULT '[]',
                    blacklist TEXT DEFAULT '[]',
                    
                    action TEXT DEFAULT 'delete',
                    message TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    UNIQUE(chat_guid, lock_type)
                )
            ''')
            
            # جدول کلمات فیلتر شده
            await db.execute('''
                CREATE TABLE IF NOT EXISTS filtered_words (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    word TEXT,
                    
                    filter_type TEXT DEFAULT 'word',
                    severity INTEGER DEFAULT 1,
                    
                    added_by TEXT,
                    added_date TIMESTAMP,
                    
                    chat_guid TEXT DEFAULT 'global',
                    
                    action TEXT DEFAULT 'delete',
                    replacement TEXT,
                    
                    is_regex INTEGER DEFAULT 0,
                    is_case_sensitive INTEGER DEFAULT 0,
                    
                    exceptions TEXT DEFAULT '[]',
                    
                    usage_count INTEGER DEFAULT 0,
                    last_used TIMESTAMP,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    UNIQUE(word, chat_guid)
                )
            ''')
            
            # جدول پاسخ‌های خودکار
            await db.execute('''
                CREATE TABLE IF NOT EXISTS auto_replies (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    trigger TEXT,
                    response TEXT,
                    
                    reply_type TEXT DEFAULT 'exact',
                    chat_guid TEXT DEFAULT 'global',
                    
                    added_by TEXT,
                    added_date TIMESTAMP,
                    
                    is_regex INTEGER DEFAULT 0,
                    is_case_sensitive INTEGER DEFAULT 0,
                    
                    cooldown INTEGER DEFAULT 0,
                    last_used TIMESTAMP,
                    usage_count INTEGER DEFAULT 0,
                    
                    chance INTEGER DEFAULT 100,
                    
                    conditions TEXT DEFAULT '{}',
                    actions TEXT DEFAULT '[]',
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول آمار
            await db.execute('''
                CREATE TABLE IF NOT EXISTS stats (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    stat_date TEXT,
                    stat_type TEXT,
                    
                    chat_guid TEXT DEFAULT 'global',
                    user_guid TEXT DEFAULT 'global',
                    
                    messages_count INTEGER DEFAULT 0,
                    commands_count INTEGER DEFAULT 0,
                    new_members INTEGER DEFAULT 0,
                    left_members INTEGER DEFAULT 0,
                    
                    bans_count INTEGER DEFAULT 0,
                    mutes_count INTEGER DEFAULT 0,
                    warnings_count INTEGER DEFAULT 0,
                    
                    locks_changed INTEGER DEFAULT 0,
                    filters_changed INTEGER DEFAULT 0,
                    
                    total_online_time INTEGER DEFAULT 0,
                    peak_users INTEGER DEFAULT 0,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    UNIQUE(stat_date, stat_type, chat_guid, user_guid)
                )
            ''')
            
            # جدول بکاپ
            await db.execute('''
                CREATE TABLE IF NOT EXISTS backups (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    backup_name TEXT,
                    backup_type TEXT,
                    
                    backup_date TIMESTAMP,
                    backup_size INTEGER,
                    backup_path TEXT,
                    
                    created_by TEXT,
                    
                    tables TEXT DEFAULT '[]',
                    compression TEXT DEFAULT 'zip',
                    encryption TEXT DEFAULT 'none',
                    
                    restored_at TIMESTAMP,
                    restored_by TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول زمان‌بندی
            await db.execute('''
                CREATE TABLE IF NOT EXISTS scheduled_tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_name TEXT,
                    task_type TEXT,
                    
                    chat_guid TEXT,
                    message TEXT,
                    
                    schedule_time TIMESTAMP,
                    schedule_cron TEXT,
                    
                    is_recurring INTEGER DEFAULT 0,
                    recurring_interval TEXT,
                    
                    status TEXT DEFAULT 'pending',
                    
                    created_by TEXT,
                    created_date TIMESTAMP,
                    
                    executed_at TIMESTAMP,
                    executed_by TEXT,
                    
                    result TEXT,
                    error TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول دستورات سفارشی
            await db.execute('''
                CREATE TABLE IF NOT EXISTS custom_commands (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    command TEXT,
                    response TEXT,
                    
                    command_type TEXT DEFAULT 'text',
                    chat_guid TEXT,
                    
                    added_by TEXT,
                    added_date TIMESTAMP,
                    
                    access_level INTEGER DEFAULT 1,
                    
                    cooldown INTEGER DEFAULT 0,
                    usage_count INTEGER DEFAULT 0,
                    last_used TIMESTAMP,
                    
                    conditions TEXT DEFAULT '{}',
                    actions TEXT DEFAULT '[]',
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    UNIQUE(command, chat_guid)
                )
            ''')
            
            # جدول پلاگین‌ها
            await db.execute('''
                CREATE TABLE IF NOT EXISTS plugins (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    plugin_name TEXT UNIQUE,
                    plugin_version TEXT,
                    
                    is_active INTEGER DEFAULT 1,
                    is_core INTEGER DEFAULT 0,
                    
                    settings TEXT DEFAULT '{}',
                    permissions TEXT DEFAULT '{}',
                    
                    installed_by TEXT,
                    installed_date TIMESTAMP,
                    
                    updated_by TEXT,
                    updated_date TIMESTAMP,
                    
                    description TEXT,
                    author TEXT,
                    
                    dependencies TEXT DEFAULT '[]',
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول لاگ‌ها
            await db.execute('''
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    log_level TEXT,
                    log_type TEXT,
                    
                    user_guid TEXT,
                    chat_guid TEXT,
                    
                    action TEXT,
                    details TEXT,
                    
                    ip_address TEXT,
                    user_agent TEXT,
                    
                    response_time REAL,
                    success INTEGER DEFAULT 1,
                    
                    error_message TEXT,
                    traceback TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول کش
            await db.execute('''
                CREATE TABLE IF NOT EXISTS cache (
                    cache_key TEXT PRIMARY KEY,
                    cache_value TEXT,
                    
                    cache_type TEXT,
                    
                    ttl INTEGER DEFAULT 3600,
                    expires_at TIMESTAMP,
                    
                    hits_count INTEGER DEFAULT 0,
                    last_access TIMESTAMP,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول تنظیمات
            await db.execute('''
                CREATE TABLE IF NOT EXISTS settings (
                    setting_key TEXT PRIMARY KEY,
                    setting_value TEXT,
                    
                    setting_type TEXT DEFAULT 'string',
                    setting_group TEXT DEFAULT 'general',
                    
                    description TEXT,
                    
                    is_public INTEGER DEFAULT 0,
                    is_editable INTEGER DEFAULT 1,
                    
                    updated_by TEXT,
                    updated_at TIMESTAMP,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # جدول کاربران آنلاین
            await db.execute('''
                CREATE TABLE IF NOT EXISTS online_users (
                    user_guid TEXT PRIMARY KEY,
                    chat_guid TEXT,
                    
                    last_ping TIMESTAMP,
                    last_activity TIMESTAMP,
                    
                    online_time INTEGER DEFAULT 0,
                    
                    device_type TEXT,
                    platform TEXT,
                    browser TEXT,
                    
                    ip_address TEXT,
                    location TEXT,
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # ایجاد ایندکس‌ها برای سرعت بیشتر
            await db.execute('CREATE INDEX IF NOT EXISTS idx_users_access_level ON users(access_level)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_users_last_seen ON users(last_seen)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_groups_members ON groups(members_count)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_messages_chat ON messages(chat_guid)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_messages_user ON messages(user_guid)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_messages_created ON messages(created_at)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_locks_chat ON locks(chat_guid)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_filtered_words_word ON filtered_words(word)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_auto_replies_trigger ON auto_replies(trigger)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_stats_date ON stats(stat_date)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_scheduled_tasks_time ON scheduled_tasks(schedule_time)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_cache_expires ON cache(expires_at)')
            
            await db.commit()
            
        print(f"{Fore.GREEN}✅ دیتابیس با موفقیت ایجاد شد!")
    
    async def get_user(self, user_guid: str) -> Optional[Dict]:
        """گرفتن اطلاعات کاربر"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM users WHERE user_guid = ?", (user_guid,)) as cursor:
                row = await cursor.fetchone()
                if row:
                    user = dict(row)
                    # تبدیل JSON fields
                    for field in ['settings', 'permissions', 'badges']:
                        if user.get(field):
                            try:
                                user[field] = json.loads(user[field])
                            except:
                                user[field] = {} if field != 'badges' else []
                    return user
                return None
    
    async def update_user(self, user_guid: str, **kwargs):
        """به‌روزرسانی اطلاعات کاربر"""
        fields = []
        values = []
        
        for key, value in kwargs.items():
            if key in ['settings', 'permissions', 'badges']:
                if isinstance(value, (dict, list)):
                    value = json.dumps(value, ensure_ascii=False)
            
            fields.append(f"{key} = ?")
            values.append(value)
        
        values.append(user_guid)
        values.append(datetime.now())
        
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                f"UPDATE users SET {', '.join(fields)}, updated_at = ? WHERE user_guid = ?",
                values
            )
            await db.commit()
    
    async def add_user(self, user_data: Dict):
        """اضافه کردن کاربر جدید"""
        async with aiosqlite.connect(self.db_path) as db:
            
            # آماده‌سازی داده‌ها
            user_guid = user_data.get('user_guid')
            if not user_guid:
                return
            
            # تبدیل JSON fields
            settings = user_data.get('settings', {})
            if isinstance(settings, dict):
                settings = json.dumps(settings, ensure_ascii=False)
            
            permissions = user_data.get('permissions', {})
            if isinstance(permissions, dict):
                permissions = json.dumps(permissions, ensure_ascii=False)
            
            badges = user_data.get('badges', [])
            if isinstance(badges, list):
                badges = json.dumps(badges, ensure_ascii=False)
            
            now = datetime.now()
            
            await db.execute('''
                INSERT OR REPLACE INTO users (
                    user_guid, phone, first_name, last_name, username, bio,
                    language, join_date, last_seen, last_active,
                    messages_count, commands_count, reactions_count,
                    is_bot, is_verified, is_special,
                    access_level, exp_points, user_level,
                    warnings_count, mutes_count, bans_count,
                    total_spent_time, daily_usage, weekly_usage, monthly_usage,
                    settings, permissions, badges,
                    is_banned, ban_reason, ban_date, banned_by,
                    is_muted, mute_until, mute_reason, muted_by,
                    created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                user_guid,
                user_data.get('phone', ''),
                user_data.get('first_name', ''),
                user_data.get('last_name', ''),
                user_data.get('username', ''),
                user_data.get('bio', ''),
                user_data.get('language', 'fa'),
                
                user_data.get('join_date', now),
                user_data.get('last_seen', now),
                user_data.get('last_active', now),
                
                user_data.get('messages_count', 0),
                user_data.get('commands_count', 0),
                user_data.get('reactions_count', 0),
                
                user_data.get('is_bot', 0),
                user_data.get('is_verified', 0),
                user_data.get('is_special', 0),
                
                user_data.get('access_level', 1),
                user_data.get('exp_points', 0),
                user_data.get('user_level', 1),
                
                user_data.get('warnings_count', 0),
                user_data.get('mutes_count', 0),
                user_data.get('bans_count', 0),
                
                user_data.get('total_spent_time', 0),
                user_data.get('daily_usage', 0),
                user_data.get('weekly_usage', 0),
                user_data.get('monthly_usage', 0),
                
                settings,
                permissions,
                badges,
                
                user_data.get('is_banned', 0),
                user_data.get('ban_reason', ''),
                user_data.get('ban_date'),
                user_data.get('banned_by', ''),
                
                user_data.get('is_muted', 0),
                user_data.get('mute_until'),
                user_data.get('mute_reason', ''),
                user_data.get('muted_by', ''),
                
                now,
                now
            ))
            await db.commit()
    
    async def get_user_access_level(self, user_guid: str) -> int:
        """گرفتن سطح دسترسی کاربر"""
        user = await self.get_user(user_guid)
        if user:
            return user.get('access_level', 1)
        return 1
    
    async def set_user_access_level(self, user_guid: str, level: int, setter: str):
        """تنظیم سطح دسترسی کاربر"""
        await self.update_user(user_guid, access_level=level)
        
        # لاگ تغییر سطح
        await self.add_log({
            'log_level': 'INFO',
            'log_type': 'access_change',
            'user_guid': user_guid,
            'action': 'set_access_level',
            'details': json.dumps({
                'new_level': level,
                'setter': setter
            })
        })
    
    async def add_admin(self, admin_guid: str, added_by: str, permissions: Dict = None):
        """افزودن ادمین"""
        if permissions is None:
            permissions = {
                'can_ban': 1,
                'can_mute': 1,
                'can_delete': 1,
                'can_pin': 1,
                'can_lock': 1,
                'can_filter': 1,
                'can_add_admin': 0,
                'can_remove_admin': 0
            }
        
        now = datetime.now()
        
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT OR REPLACE INTO admins (
                    admin_guid, user_guid, added_by, added_date,
                    role, permissions, access_level,
                    can_ban, can_mute, can_delete, can_pin, can_lock, can_filter, can_add_admin, can_remove_admin,
                    created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                admin_guid, admin_guid, added_by, now,
                'admin', json.dumps(permissions), 4,
                permissions.get('can_ban', 1),
                permissions.get('can_mute', 1),
                permissions.get('can_delete', 1),
                permissions.get('can_pin', 1),
                permissions.get('can_lock', 1),
                permissions.get('can_filter', 1),
                permissions.get('can_add_admin', 0),
                permissions.get('can_remove_admin', 0),
                now, now
            ))
            
            await db.execute("UPDATE users SET is_admin = 1, access_level = 4 WHERE user_guid = ?", (admin_guid,))
            await db.commit()
    
    async def remove_admin(self, admin_guid: str):
        """حذف ادمین"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("DELETE FROM admins WHERE admin_guid = ?", (admin_guid,))
            await db.execute("UPDATE users SET is_admin = 0, access_level = 1 WHERE user_guid = ?", (admin_guid,))
            await db.commit()
    
    async def get_admins(self) -> List[Dict]:
        """لیست ادمین‌ها"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute('''
                SELECT u.*, a.role, a.permissions, a.added_date 
                FROM users u 
                JOIN admins a ON u.user_guid = a.admin_guid
                ORDER BY a.added_date DESC
            ''') as cursor:
                rows = await cursor.fetchall()
                admins = []
                for row in rows:
                    admin = dict(row)
                    if admin.get('permissions'):
                        try:
                            admin['permissions'] = json.loads(admin['permissions'])
                        except:
                            admin['permissions'] = {}
                    admins.append(admin)
                return admins
    
    async def set_lock(self, chat_guid: str, lock_type: str, is_locked: bool, locked_by: str, **kwargs):
        """تنظیم قفل"""
        async with aiosqlite.connect(self.db_path) as db:
            
            await db.execute('''
                INSERT OR REPLACE INTO locks (
                    chat_guid, lock_type, is_locked, locked_by, locked_date,
                    auto_unlock, unlock_at, exceptions, whitelist, blacklist, action, message,
                    updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                chat_guid, lock_type, int(is_locked), locked_by, datetime.now(),
                kwargs.get('auto_unlock', 0),
                kwargs.get('unlock_at'),
                json.dumps(kwargs.get('exceptions', [])),
                json.dumps(kwargs.get('whitelist', [])),
                json.dumps(kwargs.get('blacklist', [])),
                kwargs.get('action', 'delete'),
                kwargs.get('message', ''),
                datetime.now()
            ))
            await db.commit()
    
    async def get_lock(self, chat_guid: str, lock_type: str) -> Dict:
        """گرفتن وضعیت قفل"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM locks WHERE chat_guid = ? AND lock_type = ?",
                (chat_guid, lock_type)
            ) as cursor:
                row = await cursor.fetchone()
                if row:
                    lock = dict(row)
                    for field in ['exceptions', 'whitelist', 'blacklist']:
                        if lock.get(field):
                            try:
                                lock[field] = json.loads(lock[field])
                            except:
                                lock[field] = []
                    return lock
                return {'is_locked': 0}
    
    async def get_all_locks(self, chat_guid: str) -> Dict:
        """گرفتن همه قفل‌های یک چت"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM locks WHERE chat_guid = ?",
                (chat_guid,)
            ) as cursor:
                rows = await cursor.fetchall()
                locks = {}
                for row in rows:
                    lock = dict(row)
                    for field in ['exceptions', 'whitelist', 'blacklist']:
                        if lock.get(field):
                            try:
                                lock[field] = json.loads[field]
                            except:
                                lock[field] = []
                    locks[lock['lock_type']] = lock
                return locks
    
    async def add_filtered_word(self, word: str, added_by: str, **kwargs):
        """اضافه کردن کلمه فیلتر شده"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT OR REPLACE INTO filtered_words (
                    word, filter_type, severity, added_by, added_date,
                    chat_guid, action, replacement, is_regex, is_case_sensitive,
                    exceptions, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                word,
                kwargs.get('filter_type', 'word'),
                kwargs.get('severity', 1),
                added_by,
                datetime.now(),
                kwargs.get('chat_guid', 'global'),
                kwargs.get('action', 'delete'),
                kwargs.get('replacement', ''),
                kwargs.get('is_regex', 0),
                kwargs.get('is_case_sensitive', 0),
                json.dumps(kwargs.get('exceptions', [])),
                datetime.now()
            ))
            await db.commit()
    
    async def remove_filtered_word(self, word: str, chat_guid: str = 'global'):
        """حذف کلمه فیلتر شده"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "DELETE FROM filtered_words WHERE word = ? AND chat_guid = ?",
                (word, chat_guid)
            )
            await db.commit()
    
    async def get_filtered_words(self, chat_guid: str = 'global') -> List[Dict]:
        """لیست کلمات فیلتر شده"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM filtered_words WHERE chat_guid = ? OR chat_guid = 'global'",
                (chat_guid,)
            ) as cursor:
                rows = await cursor.fetchall()
                words = []
                for row in rows:
                    word = dict(row)
                    if word.get('exceptions'):
                        try:
                            word['exceptions'] = json.loads(word['exceptions'])
                        except:
                            word['exceptions'] = []
                    words.append(word)
                return words
    
    async def check_filtered(self, text: str, chat_guid: str = 'global') -> Tuple[bool, Optional[Dict]]:
        """بررسی متن برای کلمات فیلتر شده"""
        words = await self.get_filtered_words(chat_guid)
        
        for word_data in words:
            word = word_data['word']
            
            if word_data['is_regex']:
                if re.search(word, text, re.IGNORECASE if not word_data['is_case_sensitive'] else 0):
                    return True, word_data
            else:
                if word_data['is_case_sensitive']:
                    if word in text:
                        return True, word_data
                else:
                    if word.lower() in text.lower():
                        return True, word_data
        
        return False, None
    
    async def add_auto_reply(self, trigger: str, response: str, added_by: str, **kwargs):
        """اضافه کردن پاسخ خودکار"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT INTO auto_replies (
                    trigger, response, reply_type, chat_guid,
                    added_by, added_date, is_regex, is_case_sensitive,
                    cooldown, chance, conditions, actions,
                    updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                trigger, response,
                kwargs.get('reply_type', 'exact'),
                kwargs.get('chat_guid', 'global'),
                added_by, datetime.now(),
                kwargs.get('is_regex', 0),
                kwargs.get('is_case_sensitive', 0),
                kwargs.get('cooldown', 0),
                kwargs.get('chance', 100),
                json.dumps(kwargs.get('conditions', {})),
                json.dumps(kwargs.get('actions', [])),
                datetime.now()
            ))
            await db.commit()
    
    async def get_auto_reply(self, text: str, chat_guid: str) -> Optional[Dict]:
        """گرفتن پاسخ خودکار"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM auto_replies WHERE chat_guid = ? OR chat_guid = 'global'",
                (chat_guid,)
            ) as cursor:
                rows = await cursor.fetchall()
                
            for row in rows:
                reply = dict(row)
                
                # بررسی شانس
                if random.randint(1, 100) > reply['chance']:
                    continue
                
                # بررسی کول‌داون
                if reply['last_used']:
                    last_used = datetime.fromisoformat(reply['last_used'])
                    if (datetime.now() - last_used).seconds < reply['cooldown']:
                        continue
                
                # بررسی شرایط
                conditions = json.loads(reply['conditions']) if reply['conditions'] else {}
                if conditions:
                    # اینجا می‌تونی شرایط پیچیده رو بررسی کنی
                    pass
                
                # بررسی ماشه
                if reply['is_regex']:
                    if re.search(reply['trigger'], text, re.IGNORECASE if not reply['is_case_sensitive'] else 0):
                        await self.update_auto_reply_usage(reply['id'])
                        return reply
                else:
                    if reply['reply_type'] == 'exact':
                        if (reply['is_case_sensitive'] and text == reply['trigger']) or \
                           (not reply['is_case_sensitive'] and text.lower() == reply['trigger'].lower()):
                            await self.update_auto_reply_usage(reply['id'])
                            return reply
                    elif reply['reply_type'] == 'contains':
                        if (reply['is_case_sensitive'] and reply['trigger'] in text) or \
                           (not reply['is_case_sensitive'] and reply['trigger'].lower() in text.lower()):
                            await self.update_auto_reply_usage(reply['id'])
                            return reply
                    elif reply['reply_type'] == 'startswith':
                        if (reply['is_case_sensitive'] and text.startswith(reply['trigger'])) or \
                           (not reply['is_case_sensitive'] and text.lower().startswith(reply['trigger'].lower())):
                            await self.update_auto_reply_usage(reply['id'])
                            return reply
                    elif reply['reply_type'] == 'endswith':
                        if (reply['is_case_sensitive'] and text.endswith(reply['trigger'])) or \
                           (not reply['is_case_sensitive'] and text.lower().endswith(reply['trigger'].lower())):
                            await self.update_auto_reply_usage(reply['id'])
                            return reply
            
            return None
    
    async def update_auto_reply_usage(self, reply_id: int):
        """به‌روزرسانی آمار استفاده از پاسخ خودکار"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                UPDATE auto_replies 
                SET usage_count = usage_count + 1, last_used = ?
                WHERE id = ?
            ''', (datetime.now(), reply_id))
            await db.commit()
    
    async def add_custom_command(self, command: str, response: str, chat_guid: str, added_by: str, **kwargs):
        """اضافه کردن دستور سفارشی"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT OR REPLACE INTO custom_commands (
                    command, response, command_type, chat_guid,
                    added_by, added_date, access_level,
                    cooldown, conditions, actions,
                    updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                command, response,
                kwargs.get('command_type', 'text'),
                chat_guid,
                added_by, datetime.now(),
                kwargs.get('access_level', 1),
                kwargs.get('cooldown', 0),
                json.dumps(kwargs.get('conditions', {})),
                json.dumps(kwargs.get('actions', [])),
                datetime.now()
            ))
            await db.commit()
    
    async def get_custom_command(self, command: str, chat_guid: str) -> Optional[Dict]:
        """گرفتن دستور سفارشی"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM custom_commands WHERE command = ? AND chat_guid = ?",
                (command, chat_guid)
            ) as cursor:
                row = await cursor.fetchone()
                if row:
                    cmd = dict(row)
                    if cmd.get('conditions'):
                        try:
                            cmd['conditions'] = json.loads(cmd['conditions'])
                        except:
                            cmd['conditions'] = {}
                    if cmd.get('actions'):
                        try:
                            cmd['actions'] = json.loads(cmd['actions'])
                        except:
                            cmd['actions'] = []
                    return cmd
                return None
    
    async def update_custom_command_usage(self, command_id: int):
        """به‌روزرسانی آمار استفاده از دستور سفارشی"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                UPDATE custom_commands 
                SET usage_count = usage_count + 1, last_used = ?
                WHERE id = ?
            ''', (datetime.now(), command_id))
            await db.commit()
    
    async def add_scheduled_task(self, task_data: Dict):
        """اضافه کردن تسک زمان‌بندی شده"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT INTO scheduled_tasks (
                    task_name, task_type, chat_guid, message,
                    schedule_time, schedule_cron, is_recurring,
                    recurring_interval, status, created_by,
                    created_date, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                task_data['task_name'],
                task_data.get('task_type', 'message'),
                task_data.get('chat_guid'),
                task_data.get('message'),
                task_data.get('schedule_time'),
                task_data.get('schedule_cron'),
                task_data.get('is_recurring', 0),
                task_data.get('recurring_interval'),
                'pending',
                task_data['created_by'],
                datetime.now(),
                datetime.now(),
                datetime.now()
            ))
            await db.commit()
    
    async def get_due_tasks(self) -> List[Dict]:
        """گرفتن تسک‌های آماده اجرا"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute('''
                SELECT * FROM scheduled_tasks 
                WHERE status = 'pending' 
                AND (schedule_time <= ? OR schedule_cron IS NOT NULL)
            ''', (datetime.now(),)) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]
    
    async def update_task_status(self, task_id: int, status: str, result: str = None, error: str = None):
        """به‌روزرسانی وضعیت تسک"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                UPDATE scheduled_tasks 
                SET status = ?, executed_at = ?, result = ?, error = ?, updated_at = ?
                WHERE id = ?
            ''', (status, datetime.now(), result, error, datetime.now(), task_id))
            await db.commit()
    
    async def increment_stats(self, chat_guid: str, stat_type: str, field: str, value: int = 1):
        """افزایش آمار"""
        date = datetime.now().strftime("%Y-%m-%d")
        
        async with aiosqlite.connect(self.db_path) as db:
            # بررسی وجود رکورد
            async with db.execute(
                "SELECT id FROM stats WHERE stat_date = ? AND stat_type = ? AND chat_guid = ?",
                (date, stat_type, chat_guid)
            ) as cursor:
                row = await cursor.fetchone()
                
                if row:
                    # به‌روزرسانی
                    await db.execute(f'''
                        UPDATE stats 
                        SET {field} = {field} + ?, updated_at = ?
                        WHERE stat_date = ? AND stat_type = ? AND chat_guid = ?
                    ''', (value, datetime.now(), date, stat_type, chat_guid))
                else:
                    # ایجاد رکورد جدید
                    await db.execute(f'''
                        INSERT INTO stats (stat_date, stat_type, chat_guid, {field}, created_at)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (date, stat_type, chat_guid, value, datetime.now()))
            
            await db.commit()
    
    async def get_stats(self, chat_guid: str = 'global', days: int = 7) -> Dict:
        """گرفتن آمار"""
        stats = {}
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            
            # آمار روزانه
            async with db.execute('''
                SELECT * FROM stats 
                WHERE stat_date >= ? AND chat_guid = ?
                ORDER BY stat_date DESC
            ''', (start_date.strftime("%Y-%m-%d"), chat_guid)) as cursor:
                rows = await cursor.fetchall()
                stats['daily'] = [dict(row) for row in rows]
            
            # جمع کل
            async with db.execute('''
                SELECT 
                    SUM(messages_count) as total_messages,
                    SUM(commands_count) as total_commands,
                    SUM(new_members) as total_new_members,
                    SUM(left_members) as total_left_members,
                    SUM(bans_count) as total_bans,
                    SUM(mutes_count) as total_mutes,
                    SUM(warnings_count) as total_warnings
                FROM stats 
                WHERE stat_date >= ? AND chat_guid = ?
            ''', (start_date.strftime("%Y-%m-%d"), chat_guid)) as cursor:
                row = await cursor.fetchone()
                if row:
                    stats['total'] = dict(row)
            
            return stats
    
    async def create_backup(self, backup_name: str, created_by: str, **kwargs) -> str:
        """ایجاد بکاپ از دیتابیس"""
        if not os.path.exists(Config.BACKUP_PATH):
            os.makedirs(Config.BACKUP_PATH)
        
        backup_file = f"{Config.BACKUP_PATH}{backup_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
        
        # کپی دیتابیس
        shutil.copy2(self.db_path, backup_file)
        
        # ایجاد بکاپ فشرده
        if kwargs.get('compression') == 'zip':
            zip_file = backup_file + '.zip'
            with zipfile.ZipFile(zip_file, 'w', zipfile.ZIP_DEFLATED) as zf:
                zf.write(backup_file, os.path.basename(backup_file))
            os.remove(backup_file)
            backup_file = zip_file
        
        # ذخیره اطلاعات بکاپ
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT INTO backups (
                    backup_name, backup_type, backup_date, backup_size, backup_path,
                    created_by, tables, compression, encryption, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                backup_name,
                kwargs.get('backup_type', 'manual'),
                datetime.now(),
                os.path.getsize(backup_file),
                backup_file,
                created_by,
                json.dumps(kwargs.get('tables', [])),
                kwargs.get('compression', 'zip'),
                kwargs.get('encryption', 'none'),
                datetime.now()
            ))
            await db.commit()
        
        return backup_file
    
    async def add_log(self, log_data: Dict):
        """اضافه کردن لاگ"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT INTO logs (
                    log_level, log_type, user_guid, chat_guid,
                    action, details, ip_address, user_agent,
                    response_time, success, error_message, traceback,
                    created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                log_data.get('log_level', 'INFO'),
                log_data.get('log_type', 'general'),
                log_data.get('user_guid'),
                log_data.get('chat_guid'),
                log_data.get('action'),
                log_data.get('details'),
                log_data.get('ip_address'),
                log_data.get('user_agent'),
                log_data.get('response_time'),
                log_data.get('success', 1),
                log_data.get('error_message'),
                log_data.get('traceback'),
                datetime.now()
            ))
            await db.commit()
    
    async def set_cache(self, key: str, value: Any, ttl: int = Config.CACHE_TTL):
        """تنظیم کش"""
        expires_at = datetime.now() + timedelta(seconds=ttl)
        
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT OR REPLACE INTO cache (
                    cache_key, cache_value, cache_type,
                    ttl, expires_at, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                key,
                json.dumps(value, ensure_ascii=False),
                type(value).__name__,
                ttl,
                expires_at,
                datetime.now(),
                datetime.now()
            ))
            await db.commit()
    
    async def get_cache(self, key: str) -> Optional[Any]:
        """گرفتن از کش"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM cache WHERE cache_key = ? AND expires_at > ?",
                (key, datetime.now())
            ) as cursor:
                row = await cursor.fetchone()
                
                if row:
                    # به‌روزرسانی تعداد بازدید
                    await db.execute(
                        "UPDATE cache SET hits_count = hits_count + 1, last_access = ? WHERE cache_key = ?",
                        (datetime.now(), key)
                    )
                    await db.commit()
                    
                    cache = dict(row)
                    return json.loads(cache['cache_value'])
                
                return None
    
    async def clear_expired_cache(self):
        """پاک کردن کش‌های منقضی"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("DELETE FROM cache WHERE expires_at <= ?", (datetime.now(),))
            await db.commit()
    
    async def set_setting(self, key: str, value: Any, **kwargs):
        """تنظیم یک تنظیم"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT OR REPLACE INTO settings (
                    setting_key, setting_value, setting_type,
                    setting_group, description, is_public,
                    is_editable, updated_by, updated_at, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                key,
                json.dumps(value, ensure_ascii=False),
                kwargs.get('setting_type', type(value).__name__),
                kwargs.get('setting_group', 'general'),
                kwargs.get('description', ''),
                kwargs.get('is_public', 0),
                kwargs.get('is_editable', 1),
                kwargs.get('updated_by'),
                datetime.now(),
                datetime.now()
            ))
            await db.commit()
    
    async def get_setting(self, key: str) -> Optional[Any]:
        """گرفتن یک تنظیم"""
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute(
                "SELECT setting_value, setting_type FROM settings WHERE setting_key = ?",
                (key,)
            ) as cursor:
                row = await cursor.fetchone()
                
                if row:
                    value = json.loads(row[0])
                    return value
                
                return None
    
    async def get_all_settings(self) -> Dict:
        """گرفتن همه تنظیمات"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM settings") as cursor:
                rows = await cursor.fetchall()
                settings = {}
                for row in rows:
                    setting = dict(row)
                    settings[setting['setting_key']] = json.loads(setting['setting_value'])
                return settings

# ================== کلاس لاگر پیشرفته ==================
class AdvancedLogger:
    """لاگر پیشرفته با پشتیبانی از فایل و کنسول"""
    
    def __init__(self, name=__name__):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(Config.LOG_LEVEL)
        
        # فرمت لاگ
        formatter = logging.Formatter(
            Config.LOG_FORMAT,
            datefmt=Config.LOG_DATE_FORMAT
        )
        
        # فایل لاگ
        if not os.path.exists(Config.LOG_PATH):
            os.makedirs(Config.LOG_PATH)
        
        file_handler = logging.FileHandler(
            f"{Config.LOG_PATH}{Config.LOG_FILE}",
            encoding='utf-8'
        )
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)
        
        # کنسول لاگ
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        # رنگ‌ها برای کنسول
        self.colors = {
            'INFO': Fore.GREEN,
            'WARNING': Fore.YELLOW,
            'ERROR': Fore.RED,
            'DEBUG': Fore.CYAN,
            'CRITICAL': Fore.MAGENTA
        }
    
    def info(self, msg, *args, **kwargs):
        self.logger.info(msg, *args, **kwargs)
        print(f"{self.colors['INFO']}[INFO] {msg}{Style.RESET_ALL}")
    
    def warning(self, msg, *args, **kwargs):
        self.logger.warning(msg, *args, **kwargs)
        print(f"{self.colors['WARNING']}[WARNING] {msg}{Style.RESET_ALL}")
    
    def error(self, msg, *args, **kwargs):
        self.logger.error(msg, *args, **kwargs)
        print(f"{self.colors['ERROR']}[ERROR] {msg}{Style.RESET_ALL}")
    
    def debug(self, msg, *args, **kwargs):
        self.logger.debug(msg, *args, **kwargs)
        print(f"{self.colors['DEBUG']}[DEBUG] {msg}{Style.RESET_ALL}")
    
    def critical(self, msg, *args, **kwargs):
        self.logger.critical(msg, *args, **kwargs)
        print(f"{self.colors['CRITICAL']}[CRITICAL] {msg}{Style.RESET_ALL}")

# ================== کلاس اصلی ربات ==================
class MegaRubikaBot:
    """ربات سوپر مگا روبیکا - کاملترین ربات جهان"""
    
    def __init__(self, token: str = None):
        self.logger = AdvancedLogger("MegaRubikaBot")
        self.db = AdvancedDatabase()
        self.server_manager = ServerManager()
        self.token_manager = TokenManager(self.server_manager)
        
        # اطلاعات ربات
        self.token = token
        self.auth_token = None
        self.user_guid = None
        self.user_info = None
        self.owner_guid = None
        
        # تنظیمات
        self.settings = {}
        self.access_levels = ACCESS_LEVELS
        self.commands = {}
        self.handlers = {}
        
        # آمار
        self.start_time = time.time()
        self.stats = {
            'messages_received': 0,
            'messages_sent': 0,
            'commands_executed': 0,
            'errors': 0,
            'uptime': 0
        }
        
        # کش
        self.cache = {}
        
        # لاک
        self.locks = {}
        
        self.logger.info("🚀 ربات سوپر مگا روبیکا در حال راه‌اندازی...")
    
    async def initialize(self):
        """راه‌اندازی اولیه ربات"""
        self.logger.info("⚙️ در حال راه‌اندازی اولیه...")
        
        # راه‌اندازی دیتابیس
        await self.db.init_db()
        
        # بررسی سرورها
        self.logger.info("🌐 در حال بررسی سرورها...")
        best_servers = await self.server_manager.check_all_servers()
        
        if best_servers:
            self.logger.info(f"✅ {len(best_servers)} سرور فعال پیدا شد")
            for i, server in enumerate(best_servers[:3], 1):
                self.logger.info(f"   {i}. {server}")
        else:
            self.logger.warning("⚠️ هیچ سروری پیدا نشد!")
        
        # اعتبارسنجی توکن
        if self.token:
            self.logger.info("🔑 در حال اعتبارسنجی توکن...")
            is_valid = await self.token_manager.auto_validate_token(self.token)
            
            if is_valid:
                self.auth_token = self.token
                self.user_guid = self.token_manager.tokens[self.token]['user_guid']
                self.user_info = self.token_manager.tokens[self.token]
                
                # تنظیم مالک
                self.owner_guid = self.user_guid
                await self.db.set_user_access_level(self.user_guid, 999, 'system')
                
                self.logger.info(f"✅ توکن معتبر است - خوش آمدید {self.user_info.get('first_name', '')}")
            else:
                self.logger.error("❌ توکن نامعتبر است!")
                return False
        else:
            self.logger.error("❌ توکن وارد نشده است!")
            return False
        
        # تنظیم سرور اصلی
        Config.CURRENT_BASE_URL = self.server_manager.current_server
        self.logger.info(f"🌐 سرور فعلی: {Config.CURRENT_BASE_URL}")
        
        # شروع تسک‌های پس‌زمینه
        asyncio.create_task(self.background_tasks())
        
        self.logger.info("✅ راه‌اندازی اولیه کامل شد")
        return True
    
    async def background_tasks(self):
        """تسک‌های پس‌زمینه"""
        while True:
            try:
                # بررسی خودکار سرورها
                if Config.SERVER_AUTO_SWITCH:
                    await self.server_manager.check_all_servers()
                
                # پاک کردن کش منقضی
                await self.db.clear_expired_cache()
                
                # بررسی تسک‌های زمان‌بندی شده
                await self.check_scheduled_tasks()
                
                # به‌روزرسانی آمار
                self.stats['uptime'] = int(time.time() - self.start_time)
                
                await asyncio.sleep(Config.SERVER_CHECK_INTERVAL)
                
            except Exception as e:
                self.logger.error(f"خطا در تسک پس‌زمینه: {e}")
                await asyncio.sleep(60)
    
    async def check_scheduled_tasks(self):
        """بررسی تسک‌های زمان‌بندی شده"""
        tasks = await self.db.get_due_tasks()
        
        for task in tasks:
            try:
                if task['task_type'] == 'message':
                    await self.send_message(task['chat_guid'], task['message'])
                    await self.db.update_task_status(task['id'], 'completed', '✅ پیام ارسال شد')
                
                elif task['task_type'] == 'command':
                    # اجرای دستور
                    await self.db.update_task_status(task['id'], 'completed', '✅ دستور اجرا شد')
                
                # اگر تسک تکراری است، دوباره زمان‌بندی کن
                if task['is_recurring']:
                    new_task = task.copy()
                    new_task['schedule_time'] = self.calculate_next_run(task)
                    await self.db.add_scheduled_task(new_task)
                    
            except Exception as e:
                await self.db.update_task_status(task['id'], 'failed', error=str(e))
    
    def calculate_next_run(self, task: Dict) -> datetime:
        """محاسبه زمان بعدی اجرا برای تسک‌های تکراری"""
        if task['recurring_interval'] == 'daily':
            return datetime.now() + timedelta(days=1)
        elif task['recurring_interval'] == 'weekly':
            return datetime.now() + timedelta(weeks=1)
        elif task['recurring_interval'] == 'monthly':
            return datetime.now() + timedelta(days=30)
        else:
            return datetime.now() + timedelta(hours=1)
    
    async def api_request(self, method: str, data: Dict, need_auth: bool = True, retry: int = 0) -> Optional[Dict]:
        """ارسال درخواست به API روبیکا"""
        
        # گرفتن بهترین سرور
        server = Config.CURRENT_BASE_URL
        if not server or retry > 0:
            server = await self.server_manager.get_server_with_retry()
        
        headers = {
            "User-Agent": UserAgent().random,
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Accept-Language": "fa, en;q=0.9",
            "Connection": "keep-alive"
        }
        
        payload = {
            "api_version": Config.API_VERSION,
            "data": data,
            "method": method
        }
        
        if need_auth and self.auth_token:
            payload["auth"] = self.auth_token
        
        try:
            start_time = time.time()
            
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    server,
                    json=payload,
                    headers=headers,
                    timeout=Config.REQUEST_TIMEOUT,
                    ssl=False
                ) as response:
                    response_time = time.time() - start_time
                    result = await response.json()
                    
                    if result.get("status") == "OK":
                        self.stats['messages_sent'] += 1
                        await self.server_manager.report_success(server, response_time)
                        return result
                    else:
                        self.stats['errors'] += 1
                        
                        # خطا در سرور، تلاش مجدد
                        if retry < Config.MAX_RETRIES:
                            await self.server_manager.report_error(server)
                            Config.CURRENT_BASE_URL = await self.server_manager.switch_server(server)
                            return await self.api_request(method, data, need_auth, retry + 1)
                        
                        return None
                        
        except asyncio.TimeoutError:
            self.stats['errors'] += 1
            self.logger.warning(f"⏱️ Timeout در {method}")
            
            if retry < Config.MAX_RETRIES:
                await self.server_manager.report_error(server)
                Config.CURRENT_BASE_URL = await self.server_manager.switch_server(server)
                return await self.api_request(method, data, need_auth, retry + 1)
            
            return None
            
        except Exception as e:
            self.stats['errors'] += 1
            self.logger.error(f"❌ خطا در {method}: {e}")
            
            if retry < Config.MAX_RETRIES:
                await self.server_manager.report_error(server)
                Config.CURRENT_BASE_URL = await self.server_manager.switch_server(server)
                return await self.api_request(method, data, need_auth, retry + 1)
            
            return None
    
    async def send_message(self, chat_id: str, text: str, message_type: str = "Text", reply_to: int = None, **kwargs) -> bool:
        """ارسال پیام"""
        data = {
            "chat_id": chat_id,
            "text": text,
            "message_type": message_type,
            "random_id": random.randint(1000000, 9999999)
        }
        
        if reply_to:
            data["reply_to_message_id"] = reply_to
        
        # پارامترهای اضافی
        data.update(kwargs)
        
        result = await self.api_request("sendMessage", data)
        
        if result and result.get("status") == "OK":
            await self.db.increment_stats(chat_id, 'messages', 'messages_count')
            return True
        
        return False
    
    async def send_photo(self, chat_id: str, photo_path: str, caption: str = "", **kwargs) -> bool:
        """ارسال عکس"""
        # آپلود عکس
        file_id = await self.upload_file(photo_path, "image")
        
        if file_id:
            data = {
                "chat_id": chat_id,
                "file_id": file_id,
                "caption": caption,
                "message_type": "Image",
                "random_id": random.randint(1000000, 9999999)
            }
            data.update(kwargs)
            
            result = await self.api_request("sendMessage", data)
            return result and result.get("status") == "OK"
        
        return False
    
    async def send_file(self, chat_id: str, file_path: str, caption: str = "", **kwargs) -> bool:
        """ارسال فایل"""
        # آپلود فایل
        file_id = await self.upload_file(file_path, "file")
        
        if file_id:
            data = {
                "chat_id": chat_id,
                "file_id": file_id,
                "caption": caption,
                "message_type": "File",
                "random_id": random.randint(1000000, 9999999)
            }
            data.update(kwargs)
            
            result = await self.api_request("sendMessage", data)
            return result and result.get("status") == "OK"
        
        return False
    
    async def upload_file(self, file_path: str, file_type: str) -> Optional[str]:
        """آپلود فایل"""
        # اینجا کد آپلود فایل
        return None
    
    async def get_updates(self, state: str = "null") -> Optional[Dict]:
        """دریافت پیام‌های جدید"""
        data = {"state": state}
        return await self.api_request("getUpdates", data)
    
    async def get_user_info(self, user_guid: str) -> Optional[Dict]:
        """گرفتن اطلاعات کاربر"""
        # بررسی کش
        cache_key = f"user_info_{user_guid}"
        cached = await self.db.get_cache(cache_key)
        if cached:
            return cached
        
        data = {"user_guid": user_guid}
        result = await self.api_request("getUserInfo", data)
        
        if result and result.get("status") == "OK":
            user_info = result.get("data", {}).get("user", {})
            await self.db.set_cache(cache_key, user_info, ttl=3600)
            return user_info
        
        return None
    
    async def get_chat_info(self, chat_guid: str) -> Optional[Dict]:
        """گرفتن اطلاعات چت"""
        cache_key = f"chat_info_{chat_guid}"
        cached = await self.db.get_cache(cache_key)
        if cached:
            return cached
        
        data = {"chat_guid": chat_guid}
        result = await self.api_request("getChatInfo", data)
        
        if result and result.get("status") == "OK":
            chat_info = result.get("data", {}).get("chat", {})
            await self.db.set_cache(cache_key, chat_info, ttl=1800)
            return chat_info
        
        return None
    
    async def get_my_channels(self) -> List[Dict]:
        """دریافت لیست کانال‌های من"""
        cache_key = "my_channels"
        cached = await self.db.get_cache(cache_key)
        if cached:
            return cached
        
        data = {"state": "null"}
        result = await self.api_request("getMyChannels", data)
        
        if result and result.get("status") == "OK":
            channels = result.get("data", {}).get("channels", [])
            await self.db.set_cache(cache_key, channels, ttl=300)
            return channels
        
        return []
    
    async def delete_message(self, chat_id: str, message_id: int) -> bool:
        """حذف پیام"""
        data = {
            "chat_id": chat_id,
            "message_id": message_id
        }
        result = await self.api_request("deleteMessages", data)
        return result and result.get("status") == "OK"
    
    async def pin_message(self, chat_id: str, message_id: int) -> bool:
        """سنجاق پیام"""
        data = {
            "chat_id": chat_id,
            "message_id": message_id
        }
        result = await self.api_request("pinMessage", data)
        return result and result.get("status") == "OK"
    
    async def ban_user(self, chat_id: str, user_guid: str, until_date: datetime = None) -> bool:
        """بن کاربر"""
        data = {
            "chat_id": chat_id,
            "user_guid": user_guid,
            "action": "ban"
        }
        if until_date:
            data["until"] = int(until_date.timestamp())
        
        result = await self.api_request("kickChatMember", data)
        return result and result.get("status") == "OK"
    
    async def unban_user(self, chat_id: str, user_guid: str) -> bool:
        """آنبن کاربر"""
        data = {
            "chat_id": chat_id,
            "user_guid": user_guid,
            "action": "unban"
        }
        result = await self.api_request("kickChatMember", data)
        return result and result.get("status") == "OK"
    
    async def mute_user(self, chat_id: str, user_guid: str, until_date: datetime = None) -> bool:
        """میت کاربر"""
        data = {
            "chat_id": chat_id,
            "user_guid": user_guid,
            "action": "mute"
        }
        if until_date:
            data["until"] = int(until_date.timestamp())
        
        result = await self.api_request("restrictChatMember", data)
        return result and result.get("status") == "OK"
    
    async def unmute_user(self, chat_id: str, user_guid: str) -> bool:
        """آنمیت کاربر"""
        data = {
            "chat_id": chat_id,
            "user_guid": user_guid,
            "action": "unmute"
        }
        result = await self.api_request("restrictChatMember", data)
        return result and result.get("status") == "OK"
    
    async def leave_group(self, chat_id: str) -> bool:
        """خروج از گروه"""
        data = {"chat_id": chat_id}
        result = await self.api_request("leaveChat", data)
        return result and result.get("status") == "OK"
    
    async def create_poll(self, chat_id: str, question: str, options: List[str], multiple_answer: bool = False) -> bool:
        """ایجاد نظرسنجی"""
        data = {
            "chat_id": chat_id,
            "question": question,
            "options": options,
            "multiple_answer": multiple_answer,
            "random_id": random.randint(1000000, 9999999)
        }
        result = await self.api_request("sendPoll", data)
        return result and result.get("status") == "OK"
    
    async def get_access_level_description(self, level: int) -> str:
        """گرفتن توضیحات سطح دسترسی"""
        if level in self.access_levels:
            info = self.access_levels[level]
            return f"{info['icon']} **{info['persian_name']}**\n{info['description']}"
        return "👤 سطح نامشخص"
    
    async def get_user_access_level(self, user_guid: str) -> int:
        """گرفتن سطح دسترسی کاربر"""
        # اول از دیتابیس
        db_level = await self.db.get_user_access_level(user_guid)
        
        # اگر مالک
        if user_guid == self.owner_guid:
            return 999
        
        return db_level
    
    async def check_command_access(self, user_guid: str, command: str) -> Tuple[bool, str]:
        """بررسی دسترسی به دستور"""
        level = await self.get_user_access_level(user_guid)
        
        if level == 999:
            return True, "دسترسی کامل"
        
        if level == 0:
            return False, "⛔ شما مسدود شده‌اید!"
        
        # بررسی دستور در سطوح مختلف
        for lvl, info in self.access_levels.items():
            if level >= lvl:
                if command in info.get('commands', []) or "➕" in info.get('commands', []):
                    return True, f"دسترسی سطح {info['name']}"
        
        return False, "⛔ شما دسترسی به این دستور را ندارید!"
    
    async def process_command(self, message: Dict, chat_id: str, sender_id: str):
        """پردازش دستورات دریافتی"""
        text = message.get("message", "").strip()
        
        if not text.startswith("/"):
            return
        
        self.stats['commands_executed'] += 1
        await self.db.increment_stats(chat_id, 'commands', 'commands_count')
        
        # جدا کردن دستور و آرگومان‌ها
        parts = text[1:].split()
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        
        # بررسی دسترسی
        has_access, access_msg = await self.check_command_access(sender_id, command)
        if not has_access:
            await self.send_message(chat_id, access_msg)
            return
        
        # لاگ دستور
        await self.db.add_log({
            'log_level': 'INFO',
            'log_type': 'command',
            'user_guid': sender_id,
            'chat_guid': chat_id,
            'action': command,
            'details': json.dumps({'args': args})
        })
        
        # ================== دستورات عمومی (سطح 1) ==================
        
        if command == "start" or command == "help":
            await self.cmd_help(chat_id, sender_id)
        
        elif command == "time" or command == "زمان":
            await self.cmd_time(chat_id)
        
        elif command == "date" or command == "تاریخ":
            await self.cmd_date(chat_id)
        
        elif command == "joke" or command == "جوک":
            await self.cmd_joke(chat_id)
        
        elif command == "fal" or command == "فال":
            await self.cmd_fal(chat_id)
        
        elif command == "calc" or command == "محاسبه":
            await self.cmd_calc(chat_id, args)
        
        elif command == "translate" or command == "ترجمه":
            await self.cmd_translate(chat_id, args)
        
        elif command == "weather" or command == "آب و هوا":
            await self.cmd_weather(chat_id, args)
        
        elif command == "qrcode" or command == "کیوآر":
            await self.cmd_qrcode(chat_id, args)
        
        elif command == "shorten" or command == "کوتاه":
            await self.cmd_shorten(chat_id, args)
        
        elif command == "quote" or command == "نقل قول":
            await self.cmd_quote(chat_id)
        
        elif command == "fact" or command == "حقیقت":
            await self.cmd_fact(chat_id)
        
        elif command == "news" or command == "اخبار":
            await self.cmd_news(chat_id, args)
        
        # ================== دستورات سطح 2 ==================
        
        elif command == "pin" or command == "سنجاق":
            await self.cmd_pin(chat_id, args, sender_id)
        
        elif command == "poll" or command == "نظرسنجی":
            await self.cmd_poll(chat_id, args, sender_id)
        
        elif command == "stats" or command == "آمار":
            await self.cmd_stats(chat_id, args, sender_id)
        
        elif command == "members" or command == "اعضا":
            await self.cmd_members(chat_id, args, sender_id)
        
        # ================== دستورات سطح 3 ==================
        
        elif command == "warn" or command == "اخطار":
            await self.cmd_warn(chat_id, args, sender_id)
        
        elif command == "mute" or command == "سکوت":
            await self.cmd_mute(chat_id, args, sender_id)
        
        elif command == "unmute" or command == "حرف زدن":
            await self.cmd_unmute(chat_id, args, sender_id)
        
        elif command == "reports" or command == "گزارشات":
            await self.cmd_reports(chat_id, args, sender_id)
        
        elif command == "activity" or command == "فعالیت":
            await self.cmd_activity(chat_id, args, sender_id)
        
        # ================== دستورات سطح 4 ==================
        
        elif command == "lock" or command == "قفل":
            await self.cmd_lock(chat_id, args, sender_id)
        
        elif command == "unlock" or command == "باز کردن":
            await self.cmd_unlock(chat_id, args, sender_id)
        
        elif command == "ban" or command == "بن":
            await self.cmd_ban(chat_id, args, sender_id)
        
        elif command == "unban" or command == "آنبن":
            await self.cmd_unban(chat_id, args, sender_id)
        
        elif command == "delete" or command == "حذف":
            await self.cmd_delete(chat_id, args, sender_id)
        
        elif command == "setrules" or command == "قوانین":
            await self.cmd_setrules(chat_id, args, sender_id)
        
        elif command == "setwelcome" or command == "خوشامد":
            await self.cmd_setwelcome(chat_id, args, sender_id)
        
        elif command == "setgoodbye" or command == "خداحافظ":
            await self.cmd_setgoodbye(chat_id, args, sender_id)
        
        elif command == "filter" or command == "فیلتر":
            await self.cmd_filter(chat_id, args, sender_id)
        
        elif command == "unfilter" or command == "حذف فیلتر":
            await self.cmd_unfilter(chat_id, args, sender_id)
        
        elif command == "antispam" or command == "ضد اسپم":
            await self.cmd_antispam(chat_id, args, sender_id)
        
        # ================== دستورات سطح 5 ==================
        
        elif command == "addadmin" or command == "ادمین جدید":
            await self.cmd_addadmin(chat_id, args, sender_id)
        
        elif command == "removeadmin" or command == "حذف ادمین":
            await self.cmd_removeadmin(chat_id, args, sender_id)
        
        elif command == "admins" or command == "ادمین‌ها":
            await self.cmd_admins(chat_id, sender_id)
        
        elif command == "setaccess" or command == "سطح دسترسی":
            await self.cmd_setaccess(chat_id, args, sender_id)
        
        elif command == "broadcast" or command == "همگانی":
            await self.cmd_broadcast(chat_id, args, sender_id)
        
        elif command == "backup" or command == "پشتیبان":
            await self.cmd_backup(chat_id, args, sender_id)
        
        elif command == "restore" or command == "بازیابی":
            await self.cmd_restore(chat_id, args, sender_id)
        
        elif command == "settings" or command == "تنظیمات":
            await self.cmd_settings(chat_id, args, sender_id)
        
        elif command == "plugins" or command == "پلاگین‌ها":
            await self.cmd_plugins(chat_id, args, sender_id)
        
        elif command == "addcommand" or command == "دستور جدید":
            await self.cmd_addcommand(chat_id, args, sender_id)
        
        elif command == "removecommand" or command == "حذف دستور":
            await self.cmd_removecommand(chat_id, args, sender_id)
        
        # ================== دستورات سطح 999 (مالک) ==================
        
        elif command == "eval" or command == "اجرا":
            await self.cmd_eval(chat_id, args, sender_id)
        
        elif command == "exec" or command == "اجرا":
            await self.cmd_exec(chat_id, args, sender_id)
        
        elif command == "shell" or command == "شل":
            await self.cmd_shell(chat_id, args, sender_id)
        
        elif command == "reset" or command == "ریست":
            await self.cmd_reset(chat_id, args, sender_id)
        
        elif command == "transfer" or command == "انتقال":
            await self.cmd_transfer(chat_id, args, sender_id)
        
        elif command == "shutdown" or command == "خاموش":
            await self.cmd_shutdown(chat_id, sender_id)
        
        elif command == "restart" or command == "راه‌اندازی مجدد":
            await self.cmd_restart(chat_id, sender_id)
        
        elif command == "update" or command == "بروزرسانی":
            await self.cmd_update(chat_id, args, sender_id)
        
        elif command == "maintenance" or command == "نگهداری":
            await self.cmd_maintenance(chat_id, args, sender_id)
        
        elif command == "server" or command == "سرور":
            await self.cmd_server(chat_id, args, sender_id)
        
        elif command == "statsall" or command == "آمار کل":
            await self.cmd_statsall(chat_id, sender_id)
        
        elif command == "backupall" or command == "پشتیبان کل":
            await self.cmd_backupall(chat_id, args, sender_id)
        
        elif command == "restoreall" or command == "بازیابی کل":
            await self.cmd_restoreall(chat_id, args, sender_id)
        
        # دستورات سفارشی
        else:
            await self.cmd_custom(chat_id, command, args, sender_id)
    
    # ================== پیاده‌سازی دستورات ==================
    
    async def cmd_help(self, chat_id: str, sender_id: str):
        """دستور help - نمایش راهنما"""
        level = await self.get_user_access_level(sender_id)
        
        help_text = f"""🤖 **ربات سوپر مگا روبیکا**
نسخه: {Config.VERSION} | نویسنده: {Config.BOT_AUTHOR}

👤 **سطح دسترسی شما:** {ACCESS_LEVELS[level]['icon']} {ACCESS_LEVELS[level]['persian_name']}

"""
        
        # نمایش دستورات بر اساس سطح
        for lvl, info in ACCESS_LEVELS.items():
            if lvl > 0 and lvl <= level:
                help_text += f"\n{info['icon']} **{info['persian_name']}**\n"
                
                commands = info.get('commands', [])
                if commands:
                    # دسته‌بندی دستورات
                    cmds_per_line = 4
                    for i in range(0, len(commands), cmds_per_line):
                        line_cmds = commands[i:i+cmds_per_line]
                        help_text += "`" + "`  `".join(line_cmds) + "`\n"
                else:
                    help_text += "ندارد\n"
        
        help_text += f"""

📊 **آمار:**
• آپتایم: {timedelta(seconds=int(self.stats['uptime']))}
• پیام‌ها: {self.stats['messages_received']:,}
• دستورات: {self.stats['commands_executed']:,}

💡 **نکته:** برای اطلاعات بیشتر هر دستور رو با /help [دستور] بزن
"""
        
        await self.send_message(chat_id, help_text)
    
    async def cmd_time(self, chat_id: str):
        """دستور time - نمایش ساعت"""
        tz = pytz.timezone(Config.TIMEZONE)
        now = datetime.now(tz)
        
        time_text = f"""🕒 **ساعت:** {now.strftime(Config.TIME_FORMAT)}
📅 **تاریخ:** {now.strftime(Config.DATE_FORMAT)}
🗓️ **روز هفته:** {jdatetime.datetime.fromgregorian(datetime=now).strftime('%A')}"""
        
        await self.send_message(chat_id, time_text)
    
    async def cmd_date(self, chat_id: str):
        """دستور date - نمایش تاریخ"""
        tz = pytz.timezone(Config.TIMEZONE)
        now = datetime.now(tz)
        jnow = jdatetime.datetime.fromgregorian(datetime=now)
        
        date_text = f"""📅 **تاریخ شمسی:** {jnow.strftime('%Y/%m/%d')}
📆 **تاریخ میلادی:** {now.strftime('%Y/%m/%d')}
🗓️ **تاریخ قمری:** {self.get_islamic_date()}
🌙 **ماه قمری:** {self.get_islamic_month()}
"""
        
        await self.send_message(chat_id, date_text)
    
    async def cmd_joke(self, chat_id: str):
        """دستور joke - جوک"""
        jokes = [
            "یه نفر می‌پرسه چرا پشه‌ها همیشه گوش آدمو نیش می‌زنن؟ می‌گه چون اونجا نمک گیره! 😂",
            "رفتم دکتر گفتم چشمم درد می‌کنه گفت چی می‌خوری؟ گفتم پیاز گفت پس اشکال از چشمت نیست از پیازته! 😅",
            "دوتا گوسفند بودن تو چراگاه چرا می‌کردن یکی به اون یکی می‌گه این علفا رو از کجا می‌ری؟ می‌گه از اینستاگرام! 🐑",
            "رفتم مسجد دیدم یه آقایی داره با خدا حرف می‌زنه گفتم شما با خدا چطوری حرف می‌زنی؟ گفت با واتساپ! 📱",
            "یه نفر می‌گه من توی زندگیم هیچوقت گریه نکردم می‌گه چرا؟ می‌گه چون پیاز رو رنده می‌کنم می‌دم به داداشم! 🧅",
            "استاد به شاگرد: چرا همیشه دیر میای؟ شاگرد: چون هر روز صبح یه گوسفند رو می‌بینم که داره چرا می‌کنه! استاد: خب که چی؟ شاگرد: می‌خوام ببینم کِی چرب میشه! 🐑",
            "یه روز یه بچه به باباش می‌گه بابا میشه برام دوچرخه بخری؟ باباش می‌گه نه پسرم بچه می‌گه چرا؟ باباش می‌گه چون اگه برات بخرم دیگه دایی صدا نمی‌زنی! 😂",
            "دوتا عقل بودن با هم حرف می‌زدن یکی گفت من رفتم تو یه آدم دیگه گفت خوش به حالت من رفتم تو یه ایرانی! 🤦",
        ]
        
        joke = random.choice(jokes)
        await self.send_message(chat_id, f"😂 **جوک:**\n\n{joke}")
    
    async def cmd_fal(self, chat_id: str):
        """دستور fal - فال حافظ"""
        falso = [
            {
                "poem": "دوش دیدم که ملایک در می‌خانه زدند\nگل آدم بسرشتند و به پیمانه زدند",
                "interpretation": "به زودی خبرهای خوشی به شما می‌رسد. در کارهای خود مصمم باشید."
            },
            {
                "poem": "صنم عزم سفر دارد و من دلشده را\nبه خیال لب او کام sweet از شکر است",
                "interpretation": "سفری در پیش دارید که برای شما خیر و برکت دارد."
            },
            {
                "poem": "یوسف گم گشته باز آید به کنعان غم مخور\nکلبه احزان شود روزی گلستان غم مخور",
                "interpretation": "غم و اندوه شما به زودی برطرف می‌شود و شادی جای آن را می‌گیرد."
            },
            {
                "poem": "صبا به لطف بگو آن غزال رعنا را\nکه سر به کوه و بیابان تو داده‌ای ما را",
                "interpretation": "به زودی به خواسته‌های خود می‌رسید. صبور باشید."
            },
        ]
        
        fal = random.choice(falso)
        text = f"""🍃 **فال حافظ:**

{fal['poem']}

📜 **تعبیر:**
{fal['interpretation']}

✨ **امیدواریم فال خوبی بوده باشه**"""
        
        await self.send_message(chat_id, text)
    
    async def cmd_calc(self, chat_id: str, args: List[str]):
        """دستور calc - ماشین حساب"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /calc 5+3*2")
            return
        
        expression = " ".join(args)
        
        try:
            # پاکسازی عبارت
            expression = re.sub(r'[^0-9+\-*/() .]', '', expression)
            result = eval(expression)
            
            text = f"""📊 **ماشین حساب:**

`{expression} = {result:,.2f}`

✅ **نتیجه:** {result:,.2f}"""
            
            await self.send_message(chat_id, text)
            
        except ZeroDivisionError:
            await self.send_message(chat_id, "❌ **خطا:** تقسیم بر صفر!")
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا در محاسبه:** {str(e)}")
    
    async def cmd_translate(self, chat_id: str, args: List[str]):
        """دستور translate - ترجمه متن"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /translate Hello")
            return
        
        text = " ".join(args)
        
        try:
            # تشخیص زبان
            detected_lang = langdetect.detect(text)
            
            # ترجمه به فارسی
            translator = Translator()
            result = translator.translate(text, dest='fa')
            
            text = f"""🌍 **ترجمه:**

**متن اصلی:** {text}
**زبان مبدا:** {detected_lang}

**ترجمه فارسی:** {result.text}"""
            
            await self.send_message(chat_id, text)
            
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا در ترجمه:** {str(e)}")
    
    async def cmd_weather(self, chat_id: str, args: List[str]):
        """دستور weather - آب و هوا"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /weather تهران")
            return
        
        city = " ".join(args)
        
        try:
            # دریافت آب و هوا از API
            url = f"https://wttr.in/{urllib.parse.quote(city)}?format=%C+%t+%w+%h&lang=fa"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=10) as response:
                    weather = await response.text()
                    
                    text = f"""🌤️ **آب و هوای {city}:**

{weather}

🔰 **وضعیت:** {weather.split()[0] if weather else 'نامشخص'}
🌡️ **دما:** {weather.split()[1] if len(weather.split()) > 1 else 'نامشخص'}
💨 **باد:** {weather.split()[2] if len(weather.split()) > 2 else 'نامشخص'}
💧 **رطوبت:** {weather.split()[3] if len(weather.split()) > 3 else 'نامشخص'}"""
                    
                    await self.send_message(chat_id, text)
                    
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا در دریافت آب و هوا:** {str(e)}")
    
    async def cmd_qrcode(self, chat_id: str, args: List[str]):
        """دستور qrcode - ساخت QR Code"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /qrcode https://example.com")
            return
        
        text = " ".join(args)
        
        try:
            # ساخت QR Code
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(text)
            qr.make(fit=True)
            
            img = qr.make_image(fill_color="black", back_color="white")
            
            # ذخیره در حافظه
            img_bytes = BytesIO()
            img.save(img_bytes, format='PNG')
            img_bytes.seek(0)
            
            # ارسال عکس
            # اینجا باید عکس رو آپلود کنی و بفرستی
            
            await self.send_message(chat_id, "✅ QR Code ساخته شد (ارسال عکس در حال حاضر غیرفعال)")
            
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا در ساخت QR Code:** {str(e)}")
    
    async def cmd_shorten(self, chat_id: str, args: List[str]):
        """دستور shorten - کوتاه کننده لینک"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /shorten https://example.com")
            return
        
        url = args[0]
        
        try:
            # استفاده از TinyURL
            api_url = f"https://tinyurl.com/api-create.php?url={urllib.parse.quote(url)}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(api_url, timeout=10) as response:
                    short_url = await response.text()
                    
                    text = f"""🔗 **کوتاه کننده لینک:**

**لینک اصلی:** {url}
**لینک کوتاه:** {short_url}

✅ **لینک شما کوتاه شد!**"""
                    
                    await self.send_message(chat_id, text)
                    
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا در کوتاه کردن لینک:** {str(e)}")
    
    async def cmd_quote(self, chat_id: str):
        """دستور quote - نقل قول"""
        quotes = [
            {"text": "تنها راه انجام کارهای بزرگ این است که کارهایی را که انجام می‌دهید دوست داشته باشید.", "author": "استیو جابز"},
            {"text": "موفقیت نهایی نیست، شکست مرگبار نیست؛ این شجاعت ادامه دادن است که مهم است.", "author": "وینستون چرچیل"},
            {"text": "زندگی مثل دوچرخه سواری است. برای حفظ تعادل باید به حرکت ادامه دهید.", "author": "آلبرت انیشتین"},
            {"text": "بزرگترین جلال در هرگز زمین نخوردن نیست، بلکه در برخاستن پس از هر زمین خوردن است.", "author": "کنفوسیوس"},
            {"text": "آینده متعلق به کسانی است که به زیبایی رویاهایشان ایمان دارند.", "author": "النور روزولت"},
            {"text": "کاری که می‌توانید انجام دهید یا رویای انجامش را دارید، شروع کنید. جسارت نبوغ، قدرت و جادو در خود دارد.", "author": "گوته"},
        ]
        
        quote = random.choice(quotes)
        text = f"""💭 **نقل قول روز:**

« {quote['text']} »

— _{quote['author']}_"""
        
        await self.send_message(chat_id, text)
    
    async def cmd_fact(self, chat_id: str):
        """دستور fact - حقیقت جالب"""
        facts = [
            "طول رگ‌های خونی بدن انسان حدود ۱۰۰٬۰۰۰ کیلومتر است!",
            "قلب انسان در طول زندگی حدود ۳ میلیارد بار می‌تپد!",
            "شترمرغ چشمش از مغزش بزرگتر است!",
            "خرگوش‌ها نمی‌توانند استفراغ کنند!",
            "کوسه‌ها قبل از دایناسورها روی زمین بودن!",
            "عسل هرگز فاسد نمی‌شود!",
            "انسان‌ها و زرافه‌ها هر دو ۷ مهره در گردن دارن!",
            "چشم‌های شترمرغ از مغزش بزرگتره!",
            "خفاش‌ها تنها پستانداری هستن که می‌تونن پرواز کنن!",
            "اختاپوس ۳ تا قلب داره!",
        ]
        
        fact = random.choice(facts)
        await self.send_message(chat_id, f"🔍 **حقیقت جالب:**\n\n{fact}")
    
    async def cmd_news(self, chat_id: str, args: List[str]):
        """دستور news - اخبار"""
        category = args[0] if args else "عمومی"
        
        # اینجا می‌تونی از یه API خبری استفاده کنی
        news_text = f"""📰 **اخبار {category}:**

🔹 اولین خبر مهم امروز...
🔹 دومین خبر مهم امروز...
🔹 سومین خبر مهم امروز...

💡 برای اخبار بیشتر به سایت مراجعه کنید"""
        
        await self.send_message(chat_id, news_text)
    
    async def cmd_pin(self, chat_id: str, args: List[str], sender_id: str):
        """دستور pin - سنجاق پیام"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /pin 123")
            return
        
        try:
            message_id = int(args[0])
            
            if await self.pin_message(chat_id, message_id):
                await self.send_message(chat_id, "📌 **پیام با موفقیت سنجاق شد**")
            else:
                await self.send_message(chat_id, "❌ **خطا در سنجاق پیام**")
                
        except ValueError:
            await self.send_message(chat_id, "❌ **آیدی پیام باید عدد باشد**")
    
    async def cmd_poll(self, chat_id: str, args: List[str], sender_id: str):
        """دستور poll - نظرسنجی"""
        if len(args) < 3:
            await self.send_message(chat_id, "📝 **مثال:** /poll سوال؟ گزینه۱ گزینه۲ گزینه۳")
            return
        
        question = args[0]
        options = args[1:]
        
        if len(options) > 10:
            await self.send_message(chat_id, "❌ **حداکثر ۱۰ گزینه مجاز است**")
            return
        
        if await self.create_poll(chat_id, question, options):
            await self.send_message(chat_id, "📊 **نظرسنجی ایجاد شد**")
        else:
            await self.send_message(chat_id, "❌ **خطا در ایجاد نظرسنجی**")
    
    async def cmd_stats(self, chat_id: str, args: List[str], sender_id: str):
        """دستور stats - آمار"""
        stats = await self.db.get_stats(chat_id)
        
        total = stats.get('total', {})
        daily = stats.get('daily', [])
        
        text = f"""📊 **آمار گروه:**

**آمار کل:**
• پیام‌ها: {total.get('total_messages', 0):,}
• دستورات: {total.get('total_commands', 0):,}
• اعضای جدید: {total.get('total_new_members', 0):,}
• ترک‌کنندگان: {total.get('total_left_members', 0):,}
• بن‌ها: {total.get('total_bans', 0):,}
• میوت‌ها: {total.get('total_mutes', 0):,}

**آمار امروز:"""
        
        if daily:
            today = daily[0]
            text += f"""
• پیام‌ها: {today.get('messages_count', 0):,}
• دستورات: {today.get('commands_count', 0):,}
• اعضای جدید: {today.get('new_members', 0):,}
• ترک‌کنندگان: {today.get('left_members', 0):,}"""
        else:
            text += "\n• آماری ثبت نشده"
        
        await self.send_message(chat_id, text)
    
    async def cmd_members(self, chat_id: str, args: List[str], sender_id: str):
        """دستور members - اعضا"""
        chat_info = await self.get_chat_info(chat_id)
        
        if chat_info:
            text = f"""👥 **اطلاعات اعضا:**

**تعداد کل:** {chat_info.get('members_count', 0):,}
**ادمین‌ها:** {chat_info.get('admins_count', 0):,}
**ربات‌ها:** {chat_info.get('bots_count', 0):,}

**آنلاین‌ها:** {chat_info.get('online_count', 0):,}"""
        else:
            text = "❌ **خطا در دریافت اطلاعات**"
        
        await self.send_message(chat_id, text)
    
    async def cmd_warn(self, chat_id: str, args: List[str], sender_id: str):
        """دستور warn - اخطار"""
        if len(args) < 2:
            await self.send_message(chat_id, "📝 **مثال:** / warn @user دلیل")
            return
        
        target = args[0]
        reason = " ".join(args[1:])
        
        # اینجا باید کاربر رو پیدا کنی و اخطار بدی
        
        await self.send_message(chat_id, f"⚠️ **اخطار به {target}**\nدلیل: {reason}")
    
    async def cmd_mute(self, chat_id: str, args: List[str], sender_id: str):
        """دستور mute - سکوت"""
        if len(args) < 2:
            await self.send_message(chat_id, "📝 **مثال:** /mute @user 1h")
            return
        
        target = args[0]
        duration = args[1]
        
        # تبدیل مدت زمان
        seconds = self.parse_duration(duration)
        until_date = datetime.now() + timedelta(seconds=seconds)
        
        if await self.mute_user(chat_id, target, until_date):
            await self.send_message(chat_id, f"🔇 **کاربر {target} میوت شد**\nمدت: {duration}")
        else:
            await self.send_message(chat_id, "❌ **خطا در میوت کاربر**")
    
    async def cmd_unmute(self, chat_id: str, args: List[str], sender_id: str):
        """دستور unmute - حرف زدن"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /unmute @user")
            return
        
        target = args[0]
        
        if await self.unmute_user(chat_id, target):
            await self.send_message(chat_id, f"🔊 **کاربر {target} آنمیوت شد**")
        else:
            await self.send_message(chat_id, "❌ **خطا در آنمیوت کاربر**")
    
    async def cmd_reports(self, chat_id: str, args: List[str], sender_id: str):
        """دستور reports - گزارشات"""
        # اینجا می‌تونی گزارشات مختلف بدی
        await self.send_message(chat_id, "📋 **گزارشات در حال آماده‌سازی...**")
    
    async def cmd_activity(self, chat_id: str, args: List[str], sender_id: str):
        """دستور activity - فعالیت"""
        # اینجا می‌تونی فعالیت کاربران رو نشون بدی
        await self.send_message(chat_id, "📊 **فعالیت کاربران در حال آماده‌سازی...**")
    
    async def cmd_lock(self, chat_id: str, args: List[str], sender_id: str):
        """دستور lock - قفل"""
        if not args:
            types = " - ".join(Config.LOCK_TYPES)
            await self.send_message(chat_id, f"📝 **انواع قفل:**\n{types}\n\n**مثال:** /lock link")
            return
        
        lock_type = args[0].lower()
        
        if lock_type in Config.LOCK_TYPES:
            await self.db.set_lock(chat_id, lock_type, True, sender_id)
            await self.send_message(chat_id, f"🔒 **قفل {lock_type} فعال شد**")
        else:
            await self.send_message(chat_id, f"❌ **نوع قفل نامعتبر**\nانواع: {', '.join(Config.LOCK_TYPES[:5])}...")
    
    async def cmd_unlock(self, chat_id: str, args: List[str], sender_id: str):
        """دستور unlock - باز کردن قفل"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /unlock link")
            return
        
        lock_type = args[0].lower()
        
        if lock_type in Config.LOCK_TYPES:
            await self.db.set_lock(chat_id, lock_type, False, sender_id)
            await self.send_message(chat_id, f"🔓 **قفل {lock_type} غیرفعال شد**")
        else:
            await self.send_message(chat_id, f"❌ **نوع قفل نامعتبر**")
    
    async def cmd_ban(self, chat_id: str, args: List[str], sender_id: str):
        """دستور ban - بن"""
        if len(args) < 2:
            await self.send_message(chat_id, "📝 **مثال:** /ban @user 1d اسپم")
            return
        
        target = args[0]
        duration = args[1]
        reason = " ".join(args[2:]) if len(args) > 2 else "بدون دلیل"
        
        # تبدیل مدت زمان
        seconds = self.parse_duration(duration)
        until_date = datetime.now() + timedelta(seconds=seconds) if seconds > 0 else None
        
        if await self.ban_user(chat_id, target, until_date):
            text = f"""🚫 **کاربر بن شد**

**کاربر:** {target}
**مدت:** {duration if until_date else 'دائمی'}
**دلیل:** {reason}"""
            
            await self.send_message(chat_id, text)
        else:
            await self.send_message(chat_id, "❌ **خطا در بن کاربر**")
    
    async def cmd_unban(self, chat_id: str, args: List[str], sender_id: str):
        """دستور unban - آنبن"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /unban @user")
            return
        
        target = args[0]
        
        if await self.unban_user(chat_id, target):
            await self.send_message(chat_id, f"✅ **کاربر {target} آنبن شد**")
        else:
            await self.send_message(chat_id, "❌ **خطا در آنبن کاربر**")
    
    async def cmd_delete(self, chat_id: str, args: List[str], sender_id: str):
        """دستور delete - حذف پیام"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /delete 123")
            return
        
        try:
            message_id = int(args[0])
            
            if await self.delete_message(chat_id, message_id):
                await self.send_message(chat_id, "🗑️ **پیام حذف شد**")
            else:
                await self.send_message(chat_id, "❌ **خطا در حذف پیام**")
                
        except ValueError:
            await self.send_message(chat_id, "❌ **آیدی پیام باید عدد باشد**")
    
    async def cmd_setrules(self, chat_id: str, args: List[str], sender_id: str):
        """دستور setrules - تنظیم قوانین"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /setrules قانون اول، قانون دوم")
            return
        
        rules = " ".join(args)
        
        # ذخیره قوانین در دیتابیس
        settings = await self.db.get_chat_settings(chat_id)
        settings['rules'] = rules
        await self.db.save_chat_settings(chat_id, settings)
        
        await self.send_message(chat_id, "📜 **قوانین با موفقیت تنظیم شد**")
    
    async def cmd_setwelcome(self, chat_id: str, args: List[str], sender_id: str):
        """دستور setwelcome - تنظیم پیام خوشامد"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /setwelcome سلام {name} خوش آمدی")
            return
        
        welcome = " ".join(args)
        
        # ذخیره پیام خوشامد
        settings = await self.db.get_chat_settings(chat_id)
        settings['welcome'] = welcome
        await self.db.save_chat_settings(chat_id, settings)
        
        await self.send_message(chat_id, "👋 **پیام خوشامد با موفقیت تنظیم شد**")
    
    async def cmd_setgoodbye(self, chat_id: str, args: List[str], sender_id: str):
        """دستور setgoodbye - تنظیم پیام خداحافظ"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /setgoodbye {name} خدانگهدار")
            return
        
        goodbye = " ".join(args)
        
        # ذخیره پیام خداحافظ
        settings = await self.db.get_chat_settings(chat_id)
        settings['goodbye'] = goodbye
        await self.db.save_chat_settings(chat_id, settings)
        
        await self.send_message(chat_id, "👋 **پیام خداحافظ با موفقیت تنظیم شد**")
    
    async def cmd_filter(self, chat_id: str, args: List[str], sender_id: str):
        """دستور filter - فیلتر کلمه"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /filter بد")
            return
        
        word = args[0]
        
        await self.db.add_filtered_word(word, sender_id, chat_guid=chat_id)
        await self.send_message(chat_id, f"🔤 **کلمه '{word}' به لیست فیلتر اضافه شد**")
    
    async def cmd_unfilter(self, chat_id: str, args: List[str], sender_id: str):
        """دستور unfilter - حذف فیلتر"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /unfilter بد")
            return
        
        word = args[0]
        
        await self.db.remove_filtered_word(word, chat_id)
        await self.send_message(chat_id, f"🔤 **کلمه '{word}' از لیست فیلتر حذف شد**")
    
    async def cmd_antispam(self, chat_id: str, args: List[str], sender_id: str):
        """دستور antispam - تنظیم ضد اسپم"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /antispam on")
            return
        
        state = args[0].lower()
        
        if state in ['on', 'off']:
            settings = await self.db.get_chat_settings(chat_id)
            settings['antispam'] = (state == 'on')
            await self.db.save_chat_settings(chat_id, settings)
            
            await self.send_message(chat_id, f"🛡️ **ضد اسپم { 'فعال' if state == 'on' else 'غیرفعال' } شد**")
        else:
            await self.send_message(chat_id, "❌ **مقدار باید on یا off باشد**")
    
    async def cmd_addadmin(self, chat_id: str, args: List[str], sender_id: str):
        """دستور addadmin - افزودن ادمین"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /addadmin @user")
            return
        
        target = args[0]
        
        # پیدا کردن GUID کاربر
        user_guid = await self.find_user_guid(target)
        
        if user_guid:
            await self.db.add_admin(user_guid, sender_id)
            await self.send_message(chat_id, f"👑 **کاربر {target} به ادمین‌ها اضافه شد**")
        else:
            await self.send_message(chat_id, "❌ **کاربر پیدا نشد**")
    
    async def cmd_removeadmin(self, chat_id: str, args: List[str], sender_id: str):
        """دستور removeadmin - حذف ادمین"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /removeadmin @user")
            return
        
        target = args[0]
        
        # پیدا کردن GUID کاربر
        user_guid = await self.find_user_guid(target)
        
        if user_guid:
            await self.db.remove_admin(user_guid)
            await self.send_message(chat_id, f"👤 **کاربر {target} از ادمین‌ها حذف شد**")
        else:
            await self.send_message(chat_id, "❌ **کاربر پیدا نشد**")
    
    async def cmd_admins(self, chat_id: str, sender_id: str):
        """دستور admins - لیست ادمین‌ها"""
        admins = await self.db.get_admins()
        
        if admins:
            text = "👑 **لیست ادمین‌ها:**\n\n"
            for i, admin in enumerate(admins, 1):
                text += f"{i}. {admin.get('first_name', '')} - `{admin['user_guid'][:8]}...`\n"
        else:
            text = "📭 **ادمینی وجود ندارد**"
        
        await self.send_message(chat_id, text)
    
    async def cmd_setaccess(self, chat_id: str, args: List[str], sender_id: str):
        """دستور setaccess - تنظیم سطح دسترسی"""
        if len(args) < 2:
            await self.send_message(chat_id, "📝 **مثال:** /setaccess @user 4")
            return
        
        target = args[0]
        level = int(args[1])
        
        if level not in ACCESS_LEVELS:
            await self.send_message(chat_id, f"❌ **سطح نامعتبر**\nسطوح موجود: {', '.join(map(str, ACCESS_LEVELS.keys()))}")
            return
        
        # پیدا کردن GUID کاربر
        user_guid = await self.find_user_guid(target)
        
        if user_guid:
            await self.db.set_user_access_level(user_guid, level, sender_id)
            
            level_name = ACCESS_LEVELS[level]['persian_name']
            await self.send_message(chat_id, f"✅ **سطح دسترسی کاربر {target} به {level_name} تغییر کرد**")
        else:
            await self.send_message(chat_id, "❌ **کاربر پیدا نشد**")
    
    async def cmd_broadcast(self, chat_id: str, args: List[str], sender_id: str):
        """دستور broadcast - ارسال همگانی"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /broadcast سلام به همه")
            return
        
        text = " ".join(args)
        
        await self.send_message(chat_id, "📢 **ارسال همگانی شروع شد...**")
        
        # دریافت لیست همه چت‌ها
        async with aiosqlite.connect(Config.DB_PATH) as db:
            async with db.execute("SELECT chat_guid FROM groups WHERE is_active = 1") as cursor:
                async for row in cursor:
                    await self.send_message(row[0], f"📢 **پیام همگانی:**\n\n{text}")
                    await asyncio.sleep(0.5)  # جلوگیری از محدودیت
        
        await self.send_message(chat_id, "✅ **ارسال همگانی تمام شد**")
    
    async def cmd_backup(self, chat_id: str, args: List[str], sender_id: str):
        """دستور backup - پشتیبان گیری"""
        backup_name = args[0] if args else f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        backup_file = await self.db.create_backup(backup_name, sender_id)
        
        await self.send_message(chat_id, f"💾 **پشتیبان با موفقیت گرفته شد**\nمسیر: {backup_file}")
    
    async def cmd_restore(self, chat_id: str, args: List[str], sender_id: str):
        """دستور restore - بازیابی"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /restore backup_20240101_120000")
            return
        
        backup_name = args[0]
        
        # اینجا کد بازیابی
        await self.send_message(chat_id, f"🔄 **بازیابی از {backup_name} شروع شد...**")
    
    async def cmd_settings(self, chat_id: str, args: List[str], sender_id: str):
        """دستور settings - تنظیمات"""
        settings = await self.db.get_chat_settings(chat_id)
        
        text = "⚙️ **تنظیمات گروه:**\n\n"
        
        for key, value in settings.items():
            text += f"• **{key}:** {value}\n"
        
        await self.send_message(chat_id, text)
    
    async def cmd_plugins(self, chat_id: str, args: List[str], sender_id: str):
        """دستور plugins - پلاگین‌ها"""
        await self.send_message(chat_id, "🔌 **مدیریت پلاگین‌ها در حال آماده‌سازی...**")
    
    async def cmd_addcommand(self, chat_id: str, args: List[str], sender_id: str):
        """دستور addcommand - افزودن دستور سفارشی"""
        if len(args) < 2:
            await self.send_message(chat_id, "📝 **مثال:** /addcommand سلام خوش آمدید")
            return
        
        command = args[0]
        response = " ".join(args[1:])
        
        await self.db.add_custom_command(command, response, chat_id, sender_id)
        await self.send_message(chat_id, f"➕ **دستور /{command} با موفقیت اضافه شد**")
    
    async def cmd_removecommand(self, chat_id: str, args: List[str], sender_id: str):
        """دستور removecommand - حذف دستور سفارشی"""
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /removecommand سلام")
            return
        
        command = args[0]
        
        # اینجا کد حذف دستور
        await self.send_message(chat_id, f"➖ **دستور /{command} حذف شد**")
    
    async def cmd_custom(self, chat_id: str, command: str, args: List[str], sender_id: str):
        """اجرای دستورات سفارشی"""
        cmd_data = await self.db.get_custom_command(command, chat_id)
        
        if cmd_data:
            response = cmd_data['response']
            
            # جایگزینی متغیرها
            response = response.replace('{sender}', sender_id)
            response = response.replace('{args}', ' '.join(args))
            response = response.replace('{date}', datetime.now().strftime(Config.DATE_FORMAT))
            response = response.replace('{time}', datetime.now().strftime(Config.TIME_FORMAT))
            
            await self.send_message(chat_id, response)
            await self.db.update_custom_command_usage(cmd_data['id'])
    
    async def cmd_eval(self, chat_id: str, args: List[str], sender_id: str):
        """دستور eval - اجرای کد پایتون (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /eval 2+2")
            return
        
        code = " ".join(args)
        
        try:
            result = eval(code)
            await self.send_message(chat_id, f"✅ **نتیجه:**\n`{result}`")
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا:**\n`{str(e)}`")
    
    async def cmd_exec(self, chat_id: str, args: List[str], sender_id: str):
        """دستور exec - اجرای کد پایتون (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /exec print('hello')")
            return
        
        code = " ".join(args)
        
        try:
            exec_globals = {}
            exec(code, exec_globals)
            await self.send_message(chat_id, "✅ **کد با موفقیت اجرا شد**")
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا:**\n`{str(e)}`")
    
    async def cmd_shell(self, chat_id: str, args: List[str], sender_id: str):
        """دستور shell - اجرای دستور سیستمی (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /shell ls -la")
            return
        
        cmd = " ".join(args)
        
        try:
            process = await asyncio.create_subprocess_shell(
                cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await process.communicate()
            
            if stdout:
                await self.send_message(chat_id, f"✅ **نتیجه:**\n`{stdout.decode()[:1000]}`")
            if stderr:
                await self.send_message(chat_id, f"⚠️ **خطا:**\n`{stderr.decode()[:1000]}`")
                
        except Exception as e:
            await self.send_message(chat_id, f"❌ **خطا:**\n`{str(e)}`")
    
    async def cmd_reset(self, chat_id: str, args: List[str], sender_id: str):
        """دستور reset - ریست تنظیمات (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        confirm = args[0] if args else ""
        
        if confirm == "yes":
            # ریست دیتابیس
            async with aiosqlite.connect(Config.DB_PATH) as db:
                await db.execute("DELETE FROM locks")
                await db.execute("DELETE FROM auto_replies")
                await db.execute("DELETE FROM custom_commands")
                await db.execute("UPDATE users SET is_admin = 0 WHERE user_guid != ?", (self.owner_guid,))
                await db.commit()
            
            await self.send_message(chat_id, "✅ **همه تنظیمات ریست شد**")
        else:
            await self.send_message(chat_id, "⚠️ **برای ریست کردن، /reset yes را بزنید**")
    
    async def cmd_transfer(self, chat_id: str, args: List[str], sender_id: str):
        """دستور transfer - انتقال مالکیت (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /transfer @user")
            return
        
        target = args[0]
        
        # پیدا کردن GUID کاربر
        user_guid = await self.find_user_guid(target)
        
        if user_guid:
            self.owner_guid = user_guid
            await self.db.set_user_access_level(user_guid, 999, sender_id)
            await self.db.set_user_access_level(sender_id, 5, sender_id)
            
            await self.send_message(chat_id, f"👑 **مالکیت به {target} منتقل شد**")
        else:
            await self.send_message(chat_id, "❌ **کاربر پیدا نشد**")
    
    async def cmd_shutdown(self, chat_id: str, sender_id: str):
        """دستور shutdown - خاموش کردن ربات (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        await self.send_message(chat_id, "🛑 **ربات در حال خاموش شدن...**")
        
        # خاموش کردن ربات
        await asyncio.sleep(2)
        sys.exit(0)
    
    async def cmd_restart(self, chat_id: str, sender_id: str):
        """دستور restart - راه‌اندازی مجدد (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        await self.send_message(chat_id, "🔄 **ربات در حال راه‌اندازی مجدد...**")
        
        # راه‌اندازی مجدد
        os.execl(sys.executable, sys.executable, *sys.argv)
    
    async def cmd_update(self, chat_id: str, args: List[str], sender_id: str):
        """دستور update - بروزرسانی ربات (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        await self.send_message(chat_id, "🔄 **بروزرسانی در حال انجام...**")
    
    async def cmd_maintenance(self, chat_id: str, args: List[str], sender_id: str):
        """دستور maintenance - حالت نگهداری (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        mode = args[0] if args else "status"
        
        if mode == "on":
            # فعال کردن حالت نگهداری
            await self.send_message(chat_id, "🔧 **حالت نگهداری فعال شد**")
        elif mode == "off":
            # غیرفعال کردن حالت نگهداری
            await self.send_message(chat_id, "✅ **حالت نگهداری غیرفعال شد**")
        else:
            await self.send_message(chat_id, "📊 **وضعیت نگهداری: غیرفعال**")
    
    async def cmd_server(self, chat_id: str, args: List[str], sender_id: str):
        """دستور server - مدیریت سرورها (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        text = f"""🌐 **وضعیت سرورها:**

**سرور فعلی:** {Config.CURRENT_BASE_URL}
**بهترین سرورها:**"""

        for i, server in enumerate(self.server_manager.best_servers[:5], 1):
            stats = self.server_manager.server_stats.get(server, {})
            text += f"\n{i}. {server}\n   ⚡ پینگ: {stats.get('response_time', 0)*1000:.0f}ms | ✅ موفق: {stats.get('success_count', 0)} | ❌ خطا: {stats.get('error_count', 0)}"
        
        await self.send_message(chat_id, text)
    
    async def cmd_statsall(self, chat_id: str, sender_id: str):
        """دستور statsall - آمار کل (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        stats = await self.db.get_stats('global')
        
        text = f"""📊 **آمار کل ربات:**

**آپتایم:** {timedelta(seconds=int(self.stats['uptime']))}
**نسخه:** {Config.VERSION}
**تاریخ:** {datetime.now().strftime(Config.DATETIME_FORMAT)}

**آمار سرور:**
• پیام‌های دریافتی: {self.stats['messages_received']:,}
• پیام‌های ارسالی: {self.stats['messages_sent']:,}
• دستورات اجرا شده: {self.stats['commands_executed']:,}
• خطاها: {self.stats['errors']:,}

**آمار دیتابیس:**
• کاربران: {stats['total'].get('total_messages', 0):,}
• پیام‌ها: {stats['total'].get('total_messages', 0):,}
• دستورات: {stats['total'].get('total_commands', 0):,}"""
        
        await self.send_message(chat_id, text)
    
    async def cmd_backupall(self, chat_id: str, args: List[str], sender_id: str):
        """دستور backupall - پشتیبان کل (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        await self.send_message(chat_id, "💾 **پشتیبان کامل در حال تهیه...**")
        
        # بکاپ کامل
        backup_file = await self.db.create_backup("full_backup", sender_id, backup_type='full')
        
        await self.send_message(chat_id, f"✅ **پشتیبان کامل گرفته شد**\nمسیر: {backup_file}")
    
    async def cmd_restoreall(self, chat_id: str, args: List[str], sender_id: str):
        """دستور restoreall - بازیابی کامل (فقط مالک)"""
        if sender_id != self.owner_guid:
            await self.send_message(chat_id, "⛔ این دستور فقط برای مالک است!")
            return
        
        if not args:
            await self.send_message(chat_id, "📝 **مثال:** /restoreall full_backup_20240101")
            return
        
        backup_name = args[0]
        
        await self.send_message(chat_id, f"🔄 **بازیابی کامل از {backup_name} شروع شد...**")
    
    # توابع کمکی
    def parse_duration(self, duration: str) -> int:
        """تبدیل مدت زمان به ثانیه"""
        duration = duration.lower()
        
        if duration.endswith('s'):
            return int(duration[:-1])
        elif duration.endswith('m'):
            return int(duration[:-1]) * 60
        elif duration.endswith('h'):
            return int(duration[:-1]) * 3600
        elif duration.endswith('d'):
            return int(duration[:-1]) * 86400
        elif duration.endswith('w'):
            return int(duration[:-1]) * 604800
        elif duration == '0' or duration == 'permanent':
            return 0
        else:
            try:
                return int(duration)
            except:
                return 3600  # پیش‌فرض ۱ ساعت
    
    def get_islamic_date(self) -> str:
        """گرفتن تاریخ قمری"""
        # اینجا می‌تونی از یه کتابخونه استفاده کنی
        return "۱۴۴۶/۰۱/۰۱"
    
    def get_islamic_month(self) -> str:
        """گرفتن ماه قمری"""
        return "محرم"
    
    async def find_user_guid(self, identifier: str) -> Optional[str]:
        """پیدا کردن GUID کاربر از روی شناسه"""
        # اینجا باید با API چک کنی
        return identifier  # موقت
    
    async def handle_updates(self):
        """مدیریت پیام‌های دریافتی"""
        last_state = "null"
        
        self.logger.info("🚀 ربات در حال اجراست...")
        
        while True:
            try:
                result = await self.get_updates(last_state)
                
                if result and result.get("status") == "OK":
                    data = result.get("data", {})
                    last_state = data.get("state", last_state)
                    
                    for update in data.get("updates", []):
                        if update.get("type") == "NewMessage":
                            message = update.get("data", {}).get("message", {})
                            chat_id = message.get("chat_id")
                            sender_id = message.get("author_object_guid")
                            
                            self.stats['messages_received'] += 1
                            
                            # ذخیره کاربر
                            user_info = await self.get_user_info(sender_id)
                            if user_info:
                                await self.db.add_user({
                                    "user_guid": sender_id,
                                    "first_name": user_info.get('first_name', ''),
                                    "last_name": user_info.get('last_name', ''),
                                    "username": user_info.get('username', '')
                                })
                            
                            # به‌روزرسانی آخرین بازدید
                            await self.db.update_user(sender_id, last_seen=datetime.now())
                            
                            # بررسی قفل‌ها
                            text = message.get("message", "")
                            
                            # بررسی کلمات فیلتر شده
                            is_filtered, filter_data = await self.db.check_filtered(text, chat_id)
                            if is_filtered:
                                await self.delete_message(chat_id, message.get("message_id"))
                                continue
                            
                            # بررسی اسپم
                            # اینجا می‌تونی اسپم رو چک کنی
                            
                            # پردازش دستورات
                            if text.startswith("/"):
                                await self.process_command(message, chat_id, sender_id)
                            else:
                                # پاسخ خودکار
                                reply = await self.db.get_auto_reply(text, chat_id)
                                if reply:
                                    await self.send_message(chat_id, reply['response'], reply_to=message.get("message_id"))
                
                await asyncio.sleep(0.5)
                
            except KeyboardInterrupt:
                self.logger.info("🛑 ربات متوقف شد")
                break
            except Exception as e:
                self.logger.error(f"❌ خطا در حلقه اصلی: {e}")
                await asyncio.sleep(5)
    
    async def run(self):
        """اجرای اصلی ربات"""
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.YELLOW}{BANNER}")
        print(f"{Fore.CYAN}{'='*70}\n")
        
        # راه‌اندازی اولیه
        if not await self.initialize():
            self.logger.error("❌ خطا در راه‌اندازی اولیه")
            return
        
        self.logger.info(f"✅ ربات با موفقیت راه‌اندازی شد")
        self.logger.info(f"👤 کاربر: {self.user_info.get('first_name', '')} {self.user_info.get('last_name', '')}")
        self.logger.info(f"🆔 آیدی: {self.user_guid}")
        self.logger.info(f"🌐 سرور: {Config.CURRENT_BASE_URL}")
        self.logger.info(f"{Fore.CYAN}{'='*70}\n")
        
        # شروع دریافت پیام‌ها
        await self.handle_updates()

# ================== اجرای اصلی ==================
async def main():
    """تابع اصلی برنامه"""
    
    # دریافت توکن از خط فرمان یا محیط
    parser = argparse.ArgumentParser(description='ربات سوپر مگا روبیکا')
    parser.add_argument('--token', '-t', help='توکن ربات روبیکا')
    parser.add_argument('--server', '-s', action='store_true', help='حالت سرور')
    
    args = parser.parse_args()
    
    # توکن رو از environment variable هم می‌تونی بگیری
    token = args.token or os.environ.get('RUBAKA_TOKEN')
    
    if not token:
        print(f"{Fore.RED}❌ لطفاً توکن ربات را وارد کنید!")
        print(f"{Fore.YELLOW}مثال: python megarbot.py --token YOUR_TOKEN")
        print(f"{Fore.YELLOW}یا: export RUBAKA_TOKEN=YOUR_TOKEN")
        return
    
    # ایجاد و اجرای ربات
    bot = MegaRubikaBot(token)
    
    try:
        await bot.run()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}👋 خداحافظ!")
    except Exception as e:
        print(f"{Fore.RED}❌ خطای ناگهانی: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())