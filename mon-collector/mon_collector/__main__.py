import mon_collector.app

app = mon_collector.app.App()
if not app.run():
    exit(255)
