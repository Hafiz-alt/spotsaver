from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import threading, functools, json, os, argparse
from playwright.sync_api import sync_playwright
repo = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--capture', action='store_true', help='Save only synthetic screenshots')
args = parser.parse_args()
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        self.path = self.path.removeprefix('/spotsaver') or '/'
        return super().do_GET()
    def log_message(self, *args): pass
server=ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory=repo/'dist'))
threading.Thread(target=server.serve_forever,daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('PLAYWRIGHT_CHROMIUM_EXECUTABLE'), headless=True, args=['--no-sandbox','--disable-dev-shm-usage'])
    ctx=browser.new_context(viewport={'width':390,'height':844}, device_scale_factor=1.5, geolocation={'latitude':0,'longitude':0}, permissions=['geolocation'])
    page=ctx.new_page()
    page.on('pageerror',lambda err: print('pageerror',err))
    page.route('**/*', lambda route: route.continue_() if route.request.url.startswith(base + '/') else route.abort())
    seeds=[{'id':'sample-1','lat':0,'lng':0,'timestamp':'2026-12-31T09:15:00Z','note':'Demo parking: Level B2, near exit','vehicleId':'sample-vehicle'}, {'id':'sample-2','lat':0.002,'lng':0.002,'timestamp':'2026-12-30T08:05:00Z','note':'Demo parking: Bay 12, ground floor','vehicleId':'sample-vehicle'}]
    keyvals={'hasFinishedOnboarding':'true','memory_parking_migration_version':'1','memory_parking_last_spot':json.dumps(seeds[0]),'memory_parking_history':json.dumps(seeds),'memory_parking_vehicles':json.dumps([{'id':'sample-vehicle','name':'Demo Car','plateNumber':'DEMO-123','isDefault':True,'createdAt':'2026-12-30T09:00:00Z'}]),'memory_parking_active_vehicle':'sample-vehicle'}
    page.add_init_script('( () => { const entries = '+json.dumps(keyvals)+'; Object.entries(entries).forEach(([k,v]) => localStorage.setItem(k,v)); })()')
    page.goto(base + '/spotsaver/',wait_until='domcontentloaded')
    page.get_by_text('Demo Car', exact=True).wait_for(timeout=10000)
    page.get_by_text('Parking History', exact=True).click(timeout=8000)
    page.get_by_text('Demo parking: Level B2, near exit',exact=True).wait_for(timeout=8000)
    if args.capture: page.screenshot(path=repo/'assets/history.png')
    page.get_by_text('Demo parking: Level B2, near exit',exact=True).click()
    page.get_by_text('Your Spot',exact=True).wait_for(timeout=8000)
    if args.capture: page.screenshot(path=repo/'assets/save.png')
    page.get_by_text('0.000000, 0.000000', exact=True).wait_for(timeout=8000)
    page.get_by_text('Demo parking: Level B2, near exit', exact=True).filter(visible=True).wait_for(timeout=8000)
    print('History navigation and synthetic saved spot detail passed.')
    page.goto(base + '/spotsaver/', wait_until='domcontentloaded')
    page.get_by_text('Demo Car', exact=True).click(timeout=10000)
    page.get_by_text('My Vehicles', exact=True).wait_for(timeout=8000)
    page.get_by_text('DEMO-123', exact=True).filter(visible=True).wait_for(timeout=8000)
    if args.capture: page.screenshot(path=repo/'assets/vehicle.png')
    print('Synthetic vehicle navigation passed.')
    browser.close()
