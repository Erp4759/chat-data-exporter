"""Async worker for processing domains"""
import asyncio
import aiohttp
from typing import List, Dict
from PyQt6.QtCore import QThread, pyqtSignal, QObject
from .parser import parse_html


class WorkerSignals(QObject):
    """Signals for async worker communication"""
    log = pyqtSignal(str)
    result = pyqtSignal(list)
    progress = pyqtSignal(int)
    status = pyqtSignal(str)


class AsyncWorker(QThread):
    """Async worker thread for processing domains with improved performance"""
    
    def __init__(self, domains: List[str], settings: Dict, signals: WorkerSignals):
        super().__init__()
        self.domains = domains
        self.settings = settings
        self.signals = signals
        
    def run(self):
        """Run async processing"""
        asyncio.run(self.process_all_domains())
    
    async def process_all_domains(self):
        """Process all domains asynchronously with connection pooling"""
        timeout = aiohttp.ClientTimeout(total=15, connect=5)
        connector = aiohttp.TCPConnector(
            limit=100,
            limit_per_host=5,
            ttl_dns_cache=300,
            force_close=False,
            enable_cleanup_closed=True
        )
        
        headers = self.get_headers()
        
        async with aiohttp.ClientSession(
            connector=connector,
            timeout=timeout,
            headers=headers
        ) as session:
            # Create semaphore to limit concurrent requests
            semaphore = asyncio.Semaphore(self.settings['num_threads'])
            
            async def process_with_limit(domain):
                async with semaphore:
                    return await self.process_domain_async(session, domain)
            
            # Process all domains
            tasks = [process_with_limit(domain) for domain in self.domains]
            
            # Track progress
            processed = 0
            for coro in asyncio.as_completed(tasks):
                try:
                    result = await coro
                    self.signals.result.emit(result)
                except Exception as e:
                    self.signals.log.emit(f"Error: {str(e)[:100]}")
                
                processed += 1
                progress = int((processed / len(self.domains)) * 100)
                self.signals.progress.emit(progress)
    
    async def process_domain_async(self, session: aiohttp.ClientSession, domain: str) -> List[str]:
        """Process single domain with improved extraction"""
        domain = domain.strip()
        
        if not domain or any(ch in domain for ch in ['"', '{', '}']):
            self.signals.log.emit(f"Invalid domain: {domain}")
            return [domain, "Error", "Error"]
        
        # Try different URL formats
        if domain.startswith(("http://", "https://")):
            urls = [domain]
        else:
            urls = [f"https://{domain}", f"http://{domain}"]
        
        whatsapp = None
        telegram = None
        
        for url in urls:
            try:
                async with session.get(url, ssl=False, allow_redirects=True) as response:
                    if response.status == 200:
                        html = await response.text()
                        whatsapp, telegram = parse_html(html, url)
                        
                        # If found something, we can break
                        if whatsapp or telegram:
                            break
            except asyncio.TimeoutError:
                self.signals.log.emit(f"Timeout: {url}")
            except Exception:
                # Try next URL
                pass
        
        # Format results
        whatsapp_result = whatsapp if whatsapp else "Not found"
        telegram_result = telegram if telegram else "Not found"
        
        self.signals.log.emit(f"✓ {domain}: WA:{whatsapp_result[:30]}, TG:{telegram_result[:30]}")
        return [domain, whatsapp_result, telegram_result]
    
    def get_headers(self) -> Dict[str, str]:
        """Get request headers"""
        headers = {
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
            "Accept-Encoding": "gzip, deflate",
            "DNT": "1",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        }
        
        if self.settings.get('useragent'):
            headers["User-Agent"] = self.settings['useragent']
        
        return headers
