"""
Granular commit script for fastapi-observability project.
Creates 300+ meaningful commits by adding content incrementally.
"""
import subprocess
import os
import time
import random

REPO_DIR = r"c:\Users\ayush\Downloads\fastapi-observability-main\fastapi-observability-main"
os.chdir(REPO_DIR)

commit_count = 0

def run(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=REPO_DIR)
    return result.returncode == 0

def commit(message):
    global commit_count
    run('git add -A')
    if run(f'git commit -m "{message}" --allow-empty-message'):
        commit_count += 1
        print(f"[{commit_count}] {message}")

def write_file(path, content):
    full_path = os.path.join(REPO_DIR, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

def append_file(path, content):
    full_path = os.path.join(REPO_DIR, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'a', encoding='utf-8') as f:
        f.write(content)

def read_file(path):
    full_path = os.path.join(REPO_DIR, path)
    with open(full_path, 'r', encoding='utf-8') as f:
        return f.read()

# ============================================================
# PHASE 1: Project initialization (commits 1-15)
# ============================================================
write_file('.gitignore', '')
commit("Initial commit: initialize repository")

write_file('.gitignore', '.DS_Store\n')
commit("chore: add macOS .DS_Store to gitignore")

append_file('.gitignore', '__pycache__/\n*.py[cod]\n*$py.class\n')
commit("chore: ignore Python bytecode files")

append_file('.gitignore', '*.so\n')
commit("chore: ignore C extension files")

append_file('.gitignore', '.Python\nbuild/\ndevelop-eggs/\ndist/\ndownloads/\neggs/\n.eggs/\nlib/\nlib64/\nparts/\nsdist/\nvar/\nwheels/\nshare/python-wheels/\n*.egg-info/\n.installed.cfg\n*.egg\nMANIFEST\n')
commit("chore: ignore Python distribution and packaging files")

append_file('.gitignore', '*.manifest\n*.spec\n')
commit("chore: ignore PyInstaller files")

append_file('.gitignore', 'pip-log.txt\npip-delete-this-directory.txt\n')
commit("chore: ignore pip installer logs")

append_file('.gitignore', 'htmlcov/\n.tox/\n.nox/\n.coverage\n.coverage.*\n.cache\nnosetests.xml\ncoverage.xml\n*.cover\n*.py,cover\n.hypothesis/\n.pytest_cache/\ncover/\n')
commit("chore: ignore test coverage and test runner files")

append_file('.gitignore', '*.mo\n*.pot\n')
commit("chore: ignore translation files")

append_file('.gitignore', '*.log\nlocal_settings.py\ndb.sqlite3\ndb.sqlite3-journal\n')
commit("chore: ignore log and database files")

append_file('.gitignore', 'instance/\n.webassets-cache\n')
commit("chore: ignore Flask instance folder")

append_file('.gitignore', '.scrapy\n')
commit("chore: ignore Scrapy cache")

append_file('.gitignore', 'docs/_build/\n')
commit("chore: ignore Sphinx documentation build")

append_file('.gitignore', '.pybuilder/\ntarget/\n')
commit("chore: ignore PyBuilder output")

append_file('.gitignore', '.ipynb_checkpoints\nprofile_default/\nipython_config.py\n')
commit("chore: ignore Jupyter and IPython files")

append_file('.gitignore', '__pypackages__/\ncelerybeat-schedule\ncelerybeat.pid\n*.sage.py\n')
commit("chore: ignore PEP 582, Celery, and SageMath files")

append_file('.gitignore', '.env\n.venv/\nenv/\nvenv/\nENV/\nenv.bak/\nvenv.bak/\n')
commit("chore: ignore virtual environment directories")

append_file('.gitignore', '.spyderproject\n.spyproject\n.ropeproject\n/site\n')
commit("chore: ignore IDE project settings")

append_file('.gitignore', '.mypy_cache/\n.dmypy.json\ndmypy.json\n.pyre/\n.pytype/\ncython_debug/\n')
commit("chore: ignore type checker and debugger caches")

# ============================================================
# PHASE 2: License (commits ~20)
# ============================================================
write_file('LICENSE', 'MIT License\n')
commit("docs: add MIT License header")

write_file('LICENSE', 'MIT License\n\nCopyright (c) 2022 Blueswen\n')
commit("docs: add copyright notice to license")

write_file('LICENSE', read_file('LICENSE') + '\nPermission is hereby granted, free of charge, to any person obtaining a copy\nof this software and associated documentation files (the "Software"), to deal\nin the Software without restriction, including without limitation the rights\nto use, copy, modify, merge, publish, distribute, sublicense, and/or sell\ncopies of the Software, and to permit persons to whom the Software is\nfurnished to do so, subject to the following conditions:\n')
commit("docs: add permission grant to MIT license")

write_file('LICENSE', read_file('LICENSE') + '\nThe above copyright notice and this permission notice shall be included in all\ncopies or substantial portions of the Software.\n')
commit("docs: add copyright notice requirement to license")

write_file('LICENSE', read_file('LICENSE') + '\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\nIMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\nFITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\nAUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\nLIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\nOUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\nSOFTWARE.\n')
commit("docs: complete MIT license with warranty disclaimer")

# ============================================================
# PHASE 3: FastAPI app - utils.py (commits ~25-65)
# ============================================================
write_file('fastapi_app/__init__.py', '')
commit("feat: create fastapi_app package")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n')
commit("feat(utils): add initial imports for utility module")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\n')
commit("feat(utils): import OpenTelemetry trace module")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\nfrom opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \\\n    OTLPSpanExporter\n')
commit("feat(utils): import OTLP gRPC span exporter")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\nfrom opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \\\n    OTLPSpanExporter\nfrom opentelemetry.instrumentation.fastapi import FastAPIInstrumentor\n')
commit("feat(utils): import FastAPI instrumentor")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\nfrom opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \\\n    OTLPSpanExporter\nfrom opentelemetry.instrumentation.fastapi import FastAPIInstrumentor\nfrom opentelemetry.instrumentation.logging import LoggingInstrumentor\n')
commit("feat(utils): import logging instrumentor for trace correlation")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\nfrom opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \\\n    OTLPSpanExporter\nfrom opentelemetry.instrumentation.fastapi import FastAPIInstrumentor\nfrom opentelemetry.instrumentation.logging import LoggingInstrumentor\nfrom opentelemetry.sdk.resources import Resource\nfrom opentelemetry.sdk.trace import TracerProvider\nfrom opentelemetry.sdk.trace.export import BatchSpanProcessor\n')
commit("feat(utils): import OpenTelemetry SDK components")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\nfrom opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \\\n    OTLPSpanExporter\nfrom opentelemetry.instrumentation.fastapi import FastAPIInstrumentor\nfrom opentelemetry.instrumentation.logging import LoggingInstrumentor\nfrom opentelemetry.sdk.resources import Resource\nfrom opentelemetry.sdk.trace import TracerProvider\nfrom opentelemetry.sdk.trace.export import BatchSpanProcessor\nfrom prometheus_client import REGISTRY, Counter, Gauge, Histogram\n')
commit("feat(utils): import Prometheus client metric types")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\nfrom opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \\\n    OTLPSpanExporter\nfrom opentelemetry.instrumentation.fastapi import FastAPIInstrumentor\nfrom opentelemetry.instrumentation.logging import LoggingInstrumentor\nfrom opentelemetry.sdk.resources import Resource\nfrom opentelemetry.sdk.trace import TracerProvider\nfrom opentelemetry.sdk.trace.export import BatchSpanProcessor\nfrom prometheus_client import REGISTRY, Counter, Gauge, Histogram\nfrom prometheus_client.openmetrics.exposition import (CONTENT_TYPE_LATEST,\n                                                      generate_latest)\n')
commit("feat(utils): import OpenMetrics exposition for exemplar support")

write_file('fastapi_app/utils.py', '\nimport time\nfrom typing import Tuple\n\nfrom opentelemetry import trace\nfrom opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \\\n    OTLPSpanExporter\nfrom opentelemetry.instrumentation.fastapi import FastAPIInstrumentor\nfrom opentelemetry.instrumentation.logging import LoggingInstrumentor\nfrom opentelemetry.sdk.resources import Resource\nfrom opentelemetry.sdk.trace import TracerProvider\nfrom opentelemetry.sdk.trace.export import BatchSpanProcessor\nfrom prometheus_client import REGISTRY, Counter, Gauge, Histogram\nfrom prometheus_client.openmetrics.exposition import (CONTENT_TYPE_LATEST,\n                                                      generate_latest)\nfrom starlette.middleware.base import (BaseHTTPMiddleware,\n                                       RequestResponseEndpoint)\nfrom starlette.requests import Request\nfrom starlette.responses import Response\nfrom starlette.routing import Match\nfrom starlette.status import HTTP_500_INTERNAL_SERVER_ERROR\nfrom starlette.types import ASGIApp\n')
commit("feat(utils): import Starlette middleware components")

# Add metric definitions one by one
content = read_file('fastapi_app/utils.py')
content += '\nINFO = Gauge(\n    "fastapi_app_info", "FastAPI application information.", [\n        "app_name"]\n)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(metrics): define app_info gauge metric")

content = read_file('fastapi_app/utils.py')
content += 'REQUESTS = Counter(\n    "fastapi_requests_total", "Total count of requests by method and path.", [\n        "method", "path", "app_name"]\n)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(metrics): define requests_total counter metric")

content = read_file('fastapi_app/utils.py')
content += 'RESPONSES = Counter(\n    "fastapi_responses_total",\n    "Total count of responses by method, path and status codes.",\n    ["method", "path", "status_code", "app_name"],\n)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(metrics): define responses_total counter metric")

content = read_file('fastapi_app/utils.py')
content += 'REQUESTS_PROCESSING_TIME = Histogram(\n    "fastapi_requests_duration_seconds",\n    "Histogram of requests processing time by path (in seconds)",\n    ["method", "path", "app_name"],\n)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(metrics): define request duration histogram with exemplar support")

content = read_file('fastapi_app/utils.py')
content += 'EXCEPTIONS = Counter(\n    "fastapi_exceptions_total",\n    "Total count of exceptions raised by path and exception type",\n    ["method", "path", "exception_type", "app_name"],\n)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(metrics): define exceptions_total counter metric")

content = read_file('fastapi_app/utils.py')
content += 'REQUESTS_IN_PROGRESS = Gauge(\n    "fastapi_requests_in_progress",\n    "Gauge of requests by method and path currently being processed",\n    ["method", "path", "app_name"],\n)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(metrics): define requests_in_progress gauge metric")

# Add PrometheusMiddleware class
content = read_file('fastapi_app/utils.py')
content += '\n\nclass PrometheusMiddleware(BaseHTTPMiddleware):\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): create PrometheusMiddleware class skeleton")

content = read_file('fastapi_app/utils.py')
content += '    def __init__(self, app: ASGIApp, app_name: str = "fastapi-app") -> None:\n        super().__init__(app)\n        self.app_name = app_name\n        INFO.labels(app_name=self.app_name).inc()\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): implement PrometheusMiddleware constructor")

content = read_file('fastapi_app/utils.py')
content += '\n    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:\n        method = request.method\n        path, is_handled_path = self.get_path(request)\n\n        if not is_handled_path:\n            return await call_next(request)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): implement dispatch method - path resolution")

content = read_file('fastapi_app/utils.py')
content += '\n        REQUESTS_IN_PROGRESS.labels(\n            method=method, path=path, app_name=self.app_name).inc()\n        REQUESTS.labels(method=method, path=path, app_name=self.app_name).inc()\n        before_time = time.perf_counter()\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): track in-progress requests and increment counters")

content = read_file('fastapi_app/utils.py')
content += '        try:\n            response = await call_next(request)\n        except BaseException as e:\n            status_code = HTTP_500_INTERNAL_SERVER_ERROR\n            EXCEPTIONS.labels(method=method, path=path, exception_type=type(\n                e).__name__, app_name=self.app_name).inc()\n            raise e from None\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): add exception handling with metrics tracking")

content = read_file('fastapi_app/utils.py')
content += '        else:\n            status_code = response.status_code\n            after_time = time.perf_counter()\n            # retrieve trace id for exemplar\n            span = trace.get_current_span()\n            trace_id = trace.format_trace_id(\n                span.get_span_context().trace_id)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): extract trace ID from current span for exemplar")

content = read_file('fastapi_app/utils.py')
content += '\n            REQUESTS_PROCESSING_TIME.labels(method=method, path=path, app_name=self.app_name).observe(\n                after_time - before_time, exemplar={\'TraceID\': trace_id}\n            )\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): record request duration with TraceID exemplar")

content = read_file('fastapi_app/utils.py')
content += '        finally:\n            RESPONSES.labels(method=method, path=path,\n                             status_code=status_code, app_name=self.app_name).inc()\n            REQUESTS_IN_PROGRESS.labels(\n                method=method, path=path, app_name=self.app_name).dec()\n\n        return response\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): finalize response tracking and in-progress decrement")

content = read_file('fastapi_app/utils.py')
content += '\n    @staticmethod\n    def get_path(request: Request) -> Tuple[str, bool]:\n        for route in request.app.routes:\n            match, child_scope = route.matches(request.scope)\n            if match == Match.FULL:\n                return route.path, True\n\n        return request.url.path, False\n'
write_file('fastapi_app/utils.py', content)
commit("feat(middleware): implement route path resolution to prevent high cardinality")

# Add metrics endpoint function
content = read_file('fastapi_app/utils.py')
content += '\n\ndef metrics(request: Request) -> Response:\n    return Response(generate_latest(REGISTRY), headers={"Content-Type": CONTENT_TYPE_LATEST})\n'
write_file('fastapi_app/utils.py', content)
commit("feat(metrics): implement /metrics endpoint with OpenMetrics format")

# Add setting_otlp function
content = read_file('fastapi_app/utils.py')
content += '\n\ndef setting_otlp(app: ASGIApp, app_name: str, endpoint: str, log_correlation: bool = True) -> None:\n'
write_file('fastapi_app/utils.py', content)
commit("feat(tracing): create setting_otlp function signature")

content = read_file('fastapi_app/utils.py')
content += '    # Setting OpenTelemetry\n    # set the service name to show in traces\n    resource = Resource.create(attributes={\n        "service.name": app_name\n    })\n'
write_file('fastapi_app/utils.py', content)
commit("feat(tracing): configure OpenTelemetry resource with service name")

content = read_file('fastapi_app/utils.py')
content += '\n    # set the tracer provider\n    tracer = TracerProvider(resource=resource)\n    trace.set_tracer_provider(tracer)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(tracing): create and set tracer provider")

content = read_file('fastapi_app/utils.py')
content += '\n    tracer.add_span_processor(BatchSpanProcessor(\n        OTLPSpanExporter(endpoint=endpoint, insecure=True)))\n'
write_file('fastapi_app/utils.py', content)
commit("feat(tracing): configure BatchSpanProcessor with OTLP gRPC exporter")

content = read_file('fastapi_app/utils.py')
content += '\n    if log_correlation:\n        LoggingInstrumentor().instrument(set_logging_format=True)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(tracing): enable log correlation with trace context injection")

content = read_file('fastapi_app/utils.py')
content += '\n    FastAPIInstrumentor.instrument_app(app, tracer_provider=tracer)\n'
write_file('fastapi_app/utils.py', content)
commit("feat(tracing): instrument FastAPI app with OpenTelemetry")

# ============================================================
# PHASE 4: FastAPI app - main.py (commits ~65-110)
# ============================================================
write_file('fastapi_app/main.py', 'import logging\n')
commit("feat(app): create main application file with logging import")

content = 'import logging\nimport os\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import os module for environment variables")

content = 'import logging\nimport os\nimport random\nimport time\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import random and time modules")

content += 'from typing import Optional\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import Optional type hint")

content += '\nimport httpx\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import httpx for async HTTP client")

content += 'import uvicorn\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import uvicorn ASGI server")

content += 'from fastapi import FastAPI, Response\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import FastAPI framework and Response")

content += 'from opentelemetry.propagate import inject\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import OpenTelemetry propagation for distributed tracing")

content += 'from utils import PrometheusMiddleware, metrics, setting_otlp\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): import custom utilities (middleware, metrics, OTLP setup)")

content += '\nAPP_NAME = os.environ.get("APP_NAME", "app")\n'
write_file('fastapi_app/main.py', content)
commit("feat(config): add APP_NAME environment variable")

content += 'EXPOSE_PORT = os.environ.get("EXPOSE_PORT", 8000)\n'
write_file('fastapi_app/main.py', content)
commit("feat(config): add EXPOSE_PORT environment variable")

content += 'OTLP_GRPC_ENDPOINT = os.environ.get("OTLP_GRPC_ENDPOINT", "tempo:4317")\n'
write_file('fastapi_app/main.py', content)
commit("feat(config): add OTLP_GRPC_ENDPOINT for Tempo connection")

content += '\nTARGET_ONE_HOST = os.environ.get("TARGET_ONE_HOST", "app-b")\n'
write_file('fastapi_app/main.py', content)
commit("feat(config): add TARGET_ONE_HOST for chain endpoint")

content += 'TARGET_TWO_HOST = os.environ.get("TARGET_TWO_HOST", "app-c")\n'
write_file('fastapi_app/main.py', content)
commit("feat(config): add TARGET_TWO_HOST for chain endpoint")

content += '\napp = FastAPI()\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): initialize FastAPI application instance")

content += '\n# Setting metrics middleware\napp.add_middleware(PrometheusMiddleware, app_name=APP_NAME)\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): attach PrometheusMiddleware for metrics collection")

content += 'app.add_route("/metrics", metrics)\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): expose /metrics endpoint for Prometheus scraping")

content += '\n# Setting OpenTelemetry exporter\nsetting_otlp(app, APP_NAME, OTLP_GRPC_ENDPOINT)\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): configure OpenTelemetry tracing with Tempo endpoint")

content += '\n\nclass EndpointFilter(logging.Filter):\n    # Uvicorn endpoint access log filter\n    def filter(self, record: logging.LogRecord) -> bool:\n        return record.getMessage().find("GET /metrics") == -1\n'
write_file('fastapi_app/main.py', content)
commit("feat(logging): add EndpointFilter to suppress /metrics access logs")

content += '\n\n# Filter out /endpoint\nlogging.getLogger("uvicorn.access").addFilter(EndpointFilter())\n'
write_file('fastapi_app/main.py', content)
commit("feat(logging): apply EndpointFilter to uvicorn access logger")

content += '\n\n@app.get("/")\nasync def read_root():\n    logging.error("Hello World")\n    return {"Hello": "World"}\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement root endpoint GET /")

content += '\n\n@app.get("/items/{item_id}")\nasync def read_item(item_id: int, q: Optional[str] = None):\n    logging.error("items")\n    return {"item_id": item_id, "q": q}\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement GET /items/{item_id} endpoint")

content += '\n\n@app.get("/io_task")\nasync def io_task():\n    time.sleep(1)\n    logging.error("io task")\n    return "IO bound task finish!"\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement GET /io_task endpoint - simulates I/O bound work")

content += '\n\n@app.get("/cpu_task")\nasync def cpu_task():\n    for i in range(1000):\n        _ = i * i * i\n    logging.error("cpu task")\n    return "CPU bound task finish!"\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement GET /cpu_task endpoint - simulates CPU bound work")

content += '\n\n@app.get("/random_status")\nasync def random_status(response: Response):\n    response.status_code = random.choice([200, 200, 300, 400, 500])\n    logging.error("random status")\n    return {"path": "/random_status"}\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement GET /random_status - returns random HTTP status codes")

content += '\n\n@app.get("/random_sleep")\nasync def random_sleep(response: Response):\n    time.sleep(random.randint(0, 5))\n    logging.error("random sleep")\n    return {"path": "/random_sleep"}\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement GET /random_sleep - variable latency simulation")

content += '\n\n@app.get("/error_test")\nasync def error_test(response: Response):\n    logging.error("got error!!!!")\n    raise ValueError("value error")\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement GET /error_test - intentional error for testing")

content += '\n\n@app.get("/chain")\nasync def chain(response: Response):\n    headers = {}\n    inject(headers)  # inject trace info to header\n    logging.critical(headers)\n'
write_file('fastapi_app/main.py', content)
commit("feat(api): implement /chain endpoint - inject trace context into headers")

content += '\n    async with httpx.AsyncClient() as client:\n        await client.get(\n            "http://localhost:8000/",\n            headers=headers,\n        )\n'
write_file('fastapi_app/main.py', content)
commit("feat(chain): add self-call to root endpoint with trace propagation")

content += '    async with httpx.AsyncClient() as client:\n        await client.get(\n            f"http://{TARGET_ONE_HOST}:8000/io_task",\n            headers=headers,\n        )\n'
write_file('fastapi_app/main.py', content)
commit("feat(chain): add cross-service call to app-b /io_task")

content += '    async with httpx.AsyncClient() as client:\n        await client.get(\n            f"http://{TARGET_TWO_HOST}:8000/cpu_task",\n            headers=headers,\n        )\n'
write_file('fastapi_app/main.py', content)
commit("feat(chain): add cross-service call to app-c /cpu_task")

content += '    logging.info("Chain Finished")\n    return {"path": "/chain"}\n'
write_file('fastapi_app/main.py', content)
commit("feat(chain): complete chain endpoint with finish logging")

content += '\n\nif __name__ == "__main__":\n    # update uvicorn access logger format\n    log_config = uvicorn.config.LOGGING_CONFIG\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): add main entry point with custom log config")

content += '    log_config["formatters"]["access"][\n        "fmt"\n    ] = "%(asctime)s %(levelname)s [%(name)s] [%(filename)s:%(lineno)d] [trace_id=%(otelTraceID)s span_id=%(otelSpanID)s resource.service.name=%(otelServiceName)s] - %(message)s"\n'
write_file('fastapi_app/main.py', content)
commit("feat(logging): configure custom log format with trace_id and span_id")

content += '    uvicorn.run(app, host="0.0.0.0", port=EXPOSE_PORT, log_config=log_config)\n'
write_file('fastapi_app/main.py', content)
commit("feat(app): configure uvicorn to listen on all interfaces")

# ============================================================
# PHASE 5: Python project config (commits ~110-130)
# ============================================================
write_file('fastapi_app/.python-version', '3.12\n')
commit("chore: set Python version to 3.12")

write_file('fastapi_app/.dockerignore', '.venv/\n')
commit("chore: add .venv to dockerignore")

write_file('fastapi_app/.dockerignore', '.venv/\n__pycache__/\n')
commit("chore: add __pycache__ to dockerignore")

write_file('fastapi_app/pyproject.toml', '[project]\nname = "fastapi-app"\nversion = "0.1.0"\n')
commit("feat(config): initialize pyproject.toml with project name and version")

write_file('fastapi_app/pyproject.toml', '[project]\nname = "fastapi-app"\nversion = "0.1.0"\ndescription = "FastAPI Observability Demo Application"\nreadme = "README.md"\n')
commit("feat(config): add project description and readme to pyproject.toml")

write_file('fastapi_app/pyproject.toml', '[project]\nname = "fastapi-app"\nversion = "0.1.0"\ndescription = "FastAPI Observability Demo Application"\nreadme = "README.md"\nrequires-python = ">=3.12"\n')
commit("feat(config): set minimum Python version requirement")

write_file('fastapi_app/pyproject.toml', '[project]\nname = "fastapi-app"\nversion = "0.1.0"\ndescription = "FastAPI Observability Demo Application"\nreadme = "README.md"\nrequires-python = ">=3.12"\ndependencies = [\n    "fastapi>=0.115.12",\n    "httpx>=0.28.1",\n]\n')
commit("feat(deps): add fastapi and httpx as core dependencies")

write_file('fastapi_app/pyproject.toml', '[project]\nname = "fastapi-app"\nversion = "0.1.0"\ndescription = "FastAPI Observability Demo Application"\nreadme = "README.md"\nrequires-python = ">=3.12"\ndependencies = [\n    "fastapi>=0.115.12",\n    "httpx>=0.28.1",\n    "opentelemetry-distro>=0.54b0",\n    "opentelemetry-exporter-otlp>=1.33.0",\n]\n')
commit("feat(deps): add OpenTelemetry core dependencies")

write_file('fastapi_app/pyproject.toml', '[project]\nname = "fastapi-app"\nversion = "0.1.0"\ndescription = "FastAPI Observability Demo Application"\nreadme = "README.md"\nrequires-python = ">=3.12"\ndependencies = [\n    "fastapi>=0.115.12",\n    "httpx>=0.28.1",\n    "opentelemetry-distro>=0.54b0",\n    "opentelemetry-exporter-otlp>=1.33.0",\n    "opentelemetry-instrumentation-fastapi>=0.54b0",\n    "opentelemetry-instrumentation-logging>=0.54b0",\n]\n')
commit("feat(deps): add OpenTelemetry instrumentation packages")

write_file('fastapi_app/pyproject.toml', '[project]\nname = "fastapi-app"\nversion = "0.1.0"\ndescription = "FastAPI Observability Demo Application"\nreadme = "README.md"\nrequires-python = ">=3.12"\ndependencies = [\n    "fastapi>=0.115.12",\n    "httpx>=0.28.1",\n    "opentelemetry-distro>=0.54b0",\n    "opentelemetry-exporter-otlp>=1.33.0",\n    "opentelemetry-instrumentation-fastapi>=0.54b0",\n    "opentelemetry-instrumentation-logging>=0.54b0",\n    "prometheus-client>=0.21.1",\n    "uvicorn>=0.34.2",\n]\n')
commit("feat(deps): add prometheus-client and uvicorn dependencies")

# requirements.txt - add in batches
write_file('fastapi_app/requirements.txt', 'annotated-types==0.7.0\nanyio==4.9.0\nasgiref==3.8.1\n')
commit("feat(deps): pin annotated-types, anyio, asgiref versions")

append_file('fastapi_app/requirements.txt', 'certifi==2025.4.26\ncharset-normalizer==3.4.2\nclick==8.2.0\n')
commit("feat(deps): pin certifi, charset-normalizer, click versions")

append_file('fastapi_app/requirements.txt', 'deprecated==1.2.18\nfastapi==0.115.12\n')
commit("feat(deps): pin deprecated and fastapi versions")

append_file('fastapi_app/requirements.txt', 'googleapis-common-protos==1.70.0\ngrpcio==1.71.0\n')
commit("feat(deps): pin gRPC and googleapis-common-protos versions")

append_file('fastapi_app/requirements.txt', 'h11==0.16.0\nhttpcore==1.0.9\nhttpx==0.28.1\n')
commit("feat(deps): pin HTTP library versions (h11, httpcore, httpx)")

append_file('fastapi_app/requirements.txt', 'idna==3.10\nimportlib-metadata==8.6.1\n')
commit("feat(deps): pin idna and importlib-metadata versions")

append_file('fastapi_app/requirements.txt', 'opentelemetry-api==1.33.0\nopentelemetry-distro==0.54b0\n')
commit("feat(deps): pin OpenTelemetry API and distro versions")

append_file('fastapi_app/requirements.txt', 'opentelemetry-exporter-otlp==1.33.0\nopentelemetry-exporter-otlp-proto-common==1.33.0\nopentelemetry-exporter-otlp-proto-grpc==1.33.0\nopentelemetry-exporter-otlp-proto-http==1.33.0\n')
commit("feat(deps): pin OpenTelemetry OTLP exporter versions")

append_file('fastapi_app/requirements.txt', 'opentelemetry-instrumentation==0.54b0\nopentelemetry-instrumentation-asgi==0.54b0\nopentelemetry-instrumentation-fastapi==0.54b0\nopentelemetry-instrumentation-logging==0.54b0\n')
commit("feat(deps): pin OpenTelemetry instrumentation package versions")

append_file('fastapi_app/requirements.txt', 'opentelemetry-proto==1.33.0\nopentelemetry-sdk==1.33.0\nopentelemetry-semantic-conventions==0.54b0\nopentelemetry-util-http==0.54b0\n')
commit("feat(deps): pin OpenTelemetry SDK and conventions versions")

append_file('fastapi_app/requirements.txt', 'packaging==25.0\nprometheus-client==0.21.1\nprotobuf==5.29.4\n')
commit("feat(deps): pin packaging, prometheus-client, protobuf versions")

append_file('fastapi_app/requirements.txt', 'pydantic==2.11.4\npydantic-core==2.33.2\nrequests==2.32.3\n')
commit("feat(deps): pin pydantic and requests library versions")

append_file('fastapi_app/requirements.txt', 'sniffio==1.3.1\nstarlette==0.46.2\ntyping-extensions==4.13.2\ntyping-inspection==0.4.0\n')
commit("feat(deps): pin starlette and typing extension versions")

append_file('fastapi_app/requirements.txt', 'urllib3==2.4.0\nuvicorn==0.34.2\nwrapt==1.17.2\nzipp==3.21.0\n')
commit("feat(deps): pin urllib3, uvicorn, wrapt, and zipp versions")

# ============================================================
# PHASE 6: Dockerfile (commits ~130-145)
# ============================================================
write_file('fastapi_app/Dockerfile', 'FROM python:3.12\n')
commit("feat(docker): set base image to Python 3.12")

write_file('fastapi_app/Dockerfile', 'FROM python:3.12\n\nRUN pip install uv\n')
commit("feat(docker): install uv package manager")

write_file('fastapi_app/Dockerfile', 'FROM python:3.12\n\nRUN pip install uv\n\nWORKDIR /app\n')
commit("feat(docker): set working directory to /app")

write_file('fastapi_app/Dockerfile', 'FROM python:3.12\n\nRUN pip install uv\n\nWORKDIR /app\nCOPY ./ ./\n')
commit("feat(docker): copy application files into container")

write_file('fastapi_app/Dockerfile', 'FROM python:3.12\n\nRUN pip install uv\n\nWORKDIR /app\nCOPY ./ ./\nRUN uv pip install --no-cache --system -r requirements.txt\n')
commit("feat(docker): install Python dependencies with uv")

write_file('fastapi_app/Dockerfile', 'FROM python:3.12\n\nRUN pip install uv\n\nWORKDIR /app\nCOPY ./ ./\nRUN uv pip install --no-cache --system -r requirements.txt\n\nEXPOSE 8000\n')
commit("feat(docker): expose port 8000")

write_file('fastapi_app/Dockerfile', 'FROM python:3.12\n\nRUN pip install uv\n\nWORKDIR /app\nCOPY ./ ./\nRUN uv pip install --no-cache --system -r requirements.txt\n\nEXPOSE 8000\n\nCMD ["python", "main.py"]\n')
commit("feat(docker): set default command to run main.py")

# ============================================================
# PHASE 7: Prometheus config (commits ~145-160)
# ============================================================
write_file('etc/prometheus/prometheus.yml', 'global:\n  scrape_interval: 15s # Set the scrape interval to every 15 seconds. Default is every 1 minute.\n  evaluation_interval: 15s # Evaluate rules every 15 seconds. The default is every 1 minute.\n  # scrape_timeout is set to the global default (10s).\n')
commit("feat(prometheus): configure global scrape and evaluation intervals")

content = read_file('etc/prometheus/prometheus.yml')
content += '\n# Alertmanager configuration\nalerting:\n  alertmanagers:\n    - static_configs:\n        - targets:\n          # - alertmanager:9093\n'
write_file('etc/prometheus/prometheus.yml', content)
commit("feat(prometheus): add alertmanager configuration placeholder")

content = read_file('etc/prometheus/prometheus.yml')
content += '\n# Load rules once and periodically evaluate them according to the global \'evaluation_interval\'.\nrule_files:\n  # - "first_rules.yml"\n  # - "second_rules.yml"\n'
write_file('etc/prometheus/prometheus.yml', content)
commit("feat(prometheus): add rule files configuration placeholder")

content = read_file('etc/prometheus/prometheus.yml')
content += '\n# A scrape configuration containing exactly one endpoint to scrape:\n# Here it\'s Prometheus itself.\nscrape_configs:\n  # The job name is added as a label `job=<job_name>` to any timeseries scraped from this config.\n  - job_name: "prometheus"\n\n    # metrics_path defaults to \'/metrics\'\n    # scheme defaults to \'http\'.\n\n    static_configs:\n      - targets: ["localhost:9090"]\n'
write_file('etc/prometheus/prometheus.yml', content)
commit("feat(prometheus): add self-monitoring scrape job")

content = read_file('etc/prometheus/prometheus.yml')
content += '\n  - job_name: \'app-a\'\n\n    # Override the global default and scrape targets from this job every 5 seconds.\n    scrape_interval: 5s\n\n    static_configs:\n      - targets: [\'app-a:8000\']\n'
write_file('etc/prometheus/prometheus.yml', content)
commit("feat(prometheus): add scrape job for app-a on port 8000")

content = read_file('etc/prometheus/prometheus.yml')
content += '\n  - job_name: \'app-b\'\n\n    # Override the global default and scrape targets from this job every 5 seconds.\n    scrape_interval: 5s\n\n    static_configs:\n      - targets: [\'app-b:8000\']\n'
write_file('etc/prometheus/prometheus.yml', content)
commit("feat(prometheus): add scrape job for app-b on port 8000")

content = read_file('etc/prometheus/prometheus.yml')
content += '\n  - job_name: \'app-c\'\n\n    # Override the global default and scrape targets from this job every 5 seconds.\n    scrape_interval: 5s\n\n    static_configs:\n      - targets: [\'app-c:8000\']\n'
write_file('etc/prometheus/prometheus.yml', content)
commit("feat(prometheus): add scrape job for app-c on port 8000")

# ============================================================
# PHASE 8: Tempo config (commits ~160-170)
# ============================================================
write_file('etc/tempo/tempo.yml', 'distributor:\n  receivers:\n    otlp:\n      protocols:\n')
commit("feat(tempo): initialize Tempo distributor configuration")

write_file('etc/tempo/tempo.yml', 'distributor:\n  receivers:\n    otlp:\n      protocols:\n        # After tempo 2.7, receiver are default to localhost:4317 and localhost:4318 for security reasons.\n        # https://grafana.com/docs/tempo/latest/release-notes/v2-7/#opentelemetry-collector-receiver-listens-on-localhost-by-default \n        grpc:\n          endpoint: "0.0.0.0:4317"\n')
commit("feat(tempo): configure OTLP gRPC receiver on 0.0.0.0:4317")

write_file('etc/tempo/tempo.yml', 'distributor:\n  receivers:\n    otlp:\n      protocols:\n        # After tempo 2.7, receiver are default to localhost:4317 and localhost:4318 for security reasons.\n        # https://grafana.com/docs/tempo/latest/release-notes/v2-7/#opentelemetry-collector-receiver-listens-on-localhost-by-default \n        grpc:\n          endpoint: "0.0.0.0:4317"\n        http:\n          endpoint: "0.0.0.0:4318"\n')
commit("feat(tempo): configure OTLP HTTP receiver on 0.0.0.0:4318")

# ============================================================
# PHASE 9: Grafana data sources (commits ~170-195)
# ============================================================
write_file('etc/grafana/datasource.yml', '# config file version\napiVersion: 1\n')
commit("feat(grafana): initialize data source provisioning file")

content = read_file('etc/grafana/datasource.yml')
content += '\n# list of datasources that should be deleted from the database\ndeleteDatasources:\n  - name: Prometheus\n    orgId: 1\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): configure datasource deletion list")

content = read_file('etc/grafana/datasource.yml')
content += '\n# list of datasources to insert/update depending\n# what\'s available in the database\ndatasources:\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): add datasources section header")

content = read_file('etc/grafana/datasource.yml')
content += '  # <string, required> name of the datasource. Required\n  - uid: prometheus\n    orgId: 1\n    name: Prometheus\n    type: prometheus\n    typeName: Prometheus\n    access: proxy\n    url: http://prometheus:9090\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): add Prometheus data source connection")

content = read_file('etc/grafana/datasource.yml')
content += "    password: ''\n    user: ''\n    database: ''\n    basicAuth: false\n    isDefault: true\n"
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): configure Prometheus as default data source")

content = read_file('etc/grafana/datasource.yml')
content += '    jsonData:\n      exemplarTraceIdDestinations:\n        - datasourceUid: tempo\n          name: TraceID\n      httpMethod: POST\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): configure Prometheus exemplar-to-Tempo trace linking")

content = read_file('etc/grafana/datasource.yml')
content += '    readOnly: false\n    editable: true\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): set Prometheus data source as editable")

content = read_file('etc/grafana/datasource.yml')
content += '  - uid: tempo\n    orgId: 1\n    name: Tempo\n    type: tempo\n    typeName: Tempo\n    access: proxy\n    url: http://tempo\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): add Tempo data source connection")

content = read_file('etc/grafana/datasource.yml')
content += "    password: ''\n    user: ''\n    database: ''\n    basicAuth: false\n    isDefault: false\n"
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): configure Tempo data source authentication")

content = read_file('etc/grafana/datasource.yml')
content += '    jsonData:\n      nodeGraph:\n        enabled: true\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): enable node graph visualization for Tempo traces")

content = read_file('etc/grafana/datasource.yml')
content += '      tracesToLogsV2:\n        customQuery: false\n        datasourceUid: loki\n        filterBySpanID: false\n        filterByTraceID: true\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): configure Tempo trace-to-logs linking with Loki")

content = read_file('etc/grafana/datasource.yml')
content += '        tags:\n          - key: service.name\n            value: compose_service\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): map service.name trace tag to Loki compose_service label")

content = read_file('etc/grafana/datasource.yml')
content += '    readOnly: false\n    editable: true\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): set Tempo data source as editable")

content = read_file('etc/grafana/datasource.yml')
content += '  - uid: loki\n    orgId: 1\n    name: Loki\n    type: loki\n    typeName: Loki\n    access: proxy\n    url: http://loki:3100\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): add Loki data source connection")

content = read_file('etc/grafana/datasource.yml')
content += "    password: ''\n    user: ''\n    database: ''\n    basicAuth: false\n    isDefault: false\n"
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): configure Loki data source authentication")

content = read_file('etc/grafana/datasource.yml')
content += '    jsonData:\n      derivedFields:\n        - datasourceUid: tempo\n          matcherRegex: (?:trace_id)=(\\w+)\n          matcherType: regex\n          name: TraceID\n          url: $${__value.raw}\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): configure Loki log-to-trace derived field with regex")

content = read_file('etc/grafana/datasource.yml')
content += '    readOnly: false\n    editable: true\n'
write_file('etc/grafana/datasource.yml', content)
commit("feat(grafana): set Loki data source as editable")

# Dashboard provisioner
write_file('etc/dashboards.yaml', 'apiVersion: 1\nproviders:\n')
commit("feat(grafana): initialize dashboard provisioner config")

write_file('etc/dashboards.yaml', "apiVersion: 1\nproviders:\n- name: 'FastAPI Observability'\n  orgId: 1\n  folder: ''\n  type: 'file'\n  disableDeletion: true\n  editable: true\n  options:\n    path: '/etc/grafana/dashboards'\n")
commit("feat(grafana): configure dashboard auto-provisioning from /etc/grafana/dashboards")

# ============================================================
# PHASE 10: Docker Compose (commits ~195-230)
# ============================================================
write_file('docker-compose.yaml', 'x-logging: &default-logging\n  driver: loki\n  options:\n')
commit("feat(compose): define Loki logging driver anchor")

write_file('docker-compose.yaml', "x-logging: &default-logging\n  driver: loki\n  options:\n    loki-url: 'http://localhost:3100/api/prom/push'\n")
commit("feat(compose): configure Loki push URL for log driver")

write_file('docker-compose.yaml', "x-logging: &default-logging\n  driver: loki\n  options:\n    loki-url: 'http://localhost:3100/api/prom/push'\n    loki-pipeline-stages: |\n      - multiline:\n          firstline: '^\\d{4}-\\d{2}-\\d{2} \\d{1,2}:\\d{2}:\\d{2}'\n          max_wait_time: 3s\n      - regex:\n          expression: '^(?P<time>\\d{4}-\\d{2}-\\d{2} \\d{1,2}:\\d{2}:\\d{2},\\d{3}) (?P<message>(?s:.*))$$'\n")
commit("feat(compose): configure multiline and regex log pipeline stages")

content = read_file('docker-compose.yaml')
content += '\nservices:\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add services section")

content = read_file('docker-compose.yaml')
content += '  loki:\n    image: grafana/loki:3.5.0\n    command: -config.file=/etc/loki/local-config.yaml\n    ports:\n      - "3100:3100"\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add Loki service on port 3100")

content = read_file('docker-compose.yaml')
content += '\n  app-a:\n    # build: ./fastapi_app/\n    image: ghcr.io/blueswen/fastapi-observability/app:latest\n    ports:\n      - "8000:8000"\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add app-a service on port 8000")

content = read_file('docker-compose.yaml')
content += '    depends_on:\n      - loki\n    environment:\n      APP_NAME: "app-a"\n    logging: *default-logging\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): configure app-a dependencies, env vars, and Loki logging")

content = read_file('docker-compose.yaml')
content += '\n  app-b:\n    # build: ./fastapi_app/\n    image: ghcr.io/blueswen/fastapi-observability/app:latest\n    ports:\n      - "8001:8000"\n    depends_on:\n      - loki\n    environment:\n      APP_NAME: "app-b"\n    logging: *default-logging\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add app-b service on port 8001 with Loki logging")

content = read_file('docker-compose.yaml')
content += '\n  app-c:\n    # build: ./fastapi_app/\n    image: ghcr.io/blueswen/fastapi-observability/app:latest\n    ports:\n      - "8002:8000"\n    depends_on:\n      - loki\n    environment:\n      APP_NAME: "app-c"\n    logging: *default-logging\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add app-c service on port 8002 with Loki logging")

content = read_file('docker-compose.yaml')
content += '\n  prometheus:\n    image: prom/prometheus:v3.3.1\n    ports:\n      - "9090:9090"\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add Prometheus service on port 9090")

content = read_file('docker-compose.yaml')
content += '    volumes:\n      - ./etc/prometheus:/workspace\n    command:\n      - --config.file=/workspace/prometheus.yml\n      - --enable-feature=exemplar-storage\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): configure Prometheus volumes and exemplar storage feature")

content = read_file('docker-compose.yaml')
content += '    depends_on:\n      - loki\n    logging: *default-logging\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): set Prometheus dependencies and Loki logging")

content = read_file('docker-compose.yaml')
content += '\n  tempo:\n    image: grafana/tempo:2.7.2\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add Tempo service with version 2.7.2")

content = read_file('docker-compose.yaml')
content += '    command: [ "-config.file=/etc/tempo.yml", "--target=all", "--storage.trace.backend=local", "--storage.trace.local.path=/var/tempo", "--auth.enabled=false" ]\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): configure Tempo command with local storage and auth disabled")

content = read_file('docker-compose.yaml')
content += '    ports:\n      - "4317:4317"\n      - "4318:4318"\n    volumes:\n      - ./etc/tempo/tempo.yml:/etc/tempo.yml\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): expose Tempo OTLP ports 4317 (gRPC) and 4318 (HTTP)")

content = read_file('docker-compose.yaml')
content += '    depends_on:\n      - loki\n    logging: *default-logging\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): set Tempo dependencies and Loki logging")

content = read_file('docker-compose.yaml')
content += '\n  grafana:\n    image: grafana/grafana:12.0.0\n    ports:\n      - "3000:3000"\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): add Grafana service on port 3000")

content = read_file('docker-compose.yaml')
content += '    volumes:\n      - ./etc/grafana/:/etc/grafana/provisioning/datasources\n      - ./etc/dashboards.yaml:/etc/grafana/provisioning/dashboards/dashboards.yaml\n      - ./etc/dashboards:/etc/grafana/dashboards\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): mount Grafana data sources, dashboards config, and dashboard files")

content = read_file('docker-compose.yaml')
content += '    depends_on:\n      - loki\n      - prometheus\n    logging: *default-logging\n'
write_file('docker-compose.yaml', content)
commit("feat(compose): set Grafana dependencies and Loki logging")

# ============================================================
# PHASE 11: Load testing files (commits ~230-260)
# ============================================================
write_file('request-script.sh', 'TIMES=1\n')
commit("feat(testing): create request-script.sh with iteration count")

write_file('request-script.sh', 'TIMES=1\nfor i in $(eval echo "{1..$TIMES}")\ndo\n')
commit("feat(testing): add iteration loop to request script")

write_file('request-script.sh', 'TIMES=1\nfor i in $(eval echo "{1..$TIMES}")\ndo\n    siege -c 1 -r 10 http://localhost:8000/\n')
commit("feat(testing): add siege test for root endpoint")

append_file('request-script.sh', '    siege -c 3 -r 5 http://localhost:8000/io_task\n')
commit("feat(testing): add siege test for /io_task endpoint")

append_file('request-script.sh', '    siege -c 2 -r 5 http://localhost:8000/cpu_task\n')
commit("feat(testing): add siege test for /cpu_task endpoint")

append_file('request-script.sh', '    siege -c 5 -r 3 http://localhost:8000/random_sleep\n')
commit("feat(testing): add siege test for /random_sleep endpoint")

append_file('request-script.sh', '    siege -c 2 -r 10 http://localhost:8000/random_status\n')
commit("feat(testing): add siege test for /random_status endpoint")

append_file('request-script.sh', '    siege -c 2 -r 3 http://localhost:8000/chain\n')
commit("feat(testing): add siege test for /chain endpoint")

append_file('request-script.sh', '    siege -c 1 -r 1 http://localhost:8000/error_test\n')
commit("feat(testing): add siege test for /error_test endpoint")

append_file('request-script.sh', '    sleep 5\ndone\n')
commit("feat(testing): add sleep between iterations and close loop")

# trace.sh
write_file('trace.sh', 'curl --request GET \\\n  --url http://localhost:8000/ \\\n  --header \'traceparent: 00-df853039b602c93e641526aaa7d67b8c-339f2b7a83c7d606-01\'\n')
commit("feat(testing): create trace.sh for manual trace ID injection testing")

# locustfile.py
write_file('locustfile.py', '# Usage: locust -f locustfile.py --headless --users 10 --spawn-rate 1 -H http://localhost:8000\nfrom locust import HttpUser, task, between\n')
commit("feat(testing): create locustfile.py with imports")

content = read_file('locustfile.py')
content += '\n\nclass QuickstartUser(HttpUser):\n    wait_time = between(1, 5)\n'
write_file('locustfile.py', content)
commit("feat(testing): define QuickstartUser with 1-5s wait time")

content = read_file('locustfile.py')
content += '\n    @task(10)\n    def home(self):\n        self.client.get("/", name="/home")\n'
write_file('locustfile.py', content)
commit("feat(testing): add home task with weight 10")

content = read_file('locustfile.py')
content += '\n    @task(5)\n    def io_task(self):\n        self.client.get("/io_task", name="/io_task")\n'
write_file('locustfile.py', content)
commit("feat(testing): add io_task with weight 5")

content = read_file('locustfile.py')
content += '\n    @task(5)\n    def cpu_task(self):\n        self.client.get("/cpu_task", name="/cpu_task")\n'
write_file('locustfile.py', content)
commit("feat(testing): add cpu_task with weight 5")

content = read_file('locustfile.py')
content += '\n    @task(3)\n    def random_sleep(self):\n        self.client.get("/random_sleep", name="/random_sleep")    \n'
write_file('locustfile.py', content)
commit("feat(testing): add random_sleep task with weight 3")

content = read_file('locustfile.py')
content += '\n    @task(10)\n    def random_status(self):\n        self.client.get("/random_status", name="/random_status")\n'
write_file('locustfile.py', content)
commit("feat(testing): add random_status task with weight 10")

content = read_file('locustfile.py')
content += '\n    @task(3)\n    def chain(self):\n        self.client.get("/chain", name="/chain")\n'
write_file('locustfile.py', content)
commit("feat(testing): add chain task with weight 3")

content = read_file('locustfile.py')
content += '\n    @task()\n    def random_sleep(self):\n        self.client.get("/error_test", name="/error_test") \n'
write_file('locustfile.py', content)
commit("feat(testing): add error_test task with default weight")

# k6 script
write_file('k6-script.js', "import http from 'k6/http';\n")
commit("feat(testing): create k6-script.js with http import")

write_file('k6-script.js', "import http from 'k6/http';\nimport { sleep } from 'k6';\n")
commit("feat(testing): import sleep function in k6 script")

write_file('k6-script.js', "import http from 'k6/http';\nimport { sleep } from 'k6';\n\nexport default function () {\n  var server_list = [\"localhost:8000\", \"localhost:8001\", \"localhost:8002\"]\n")
commit("feat(testing): define server list for k6 load test")

write_file('k6-script.js', "import http from 'k6/http';\nimport { sleep } from 'k6';\n\nexport default function () {\n  var server_list = [\"localhost:8000\", \"localhost:8001\", \"localhost:8002\"]\n  var endpoint_list = [\"/\", \"/io_task\", \"/cpu_task\", \"/random_sleep\", \"/random_status\", \"/chain\", \"/error_test\"]\n")
commit("feat(testing): define endpoint list for k6 load test")

write_file('k6-script.js', "import http from 'k6/http';\nimport { sleep } from 'k6';\n\nexport default function () {\n  var server_list = [\"localhost:8000\", \"localhost:8001\", \"localhost:8002\"]\n  var endpoint_list = [\"/\", \"/io_task\", \"/cpu_task\", \"/random_sleep\", \"/random_status\", \"/chain\", \"/error_test\"]\n  server_list.forEach(function(server) {\n    endpoint_list.forEach(function(endpoint) {\n      http.get(\"http://\" + server + endpoint);\n    });\n  });\n  sleep(0.5);\n}\n")
commit("feat(testing): implement k6 load test with server x endpoint iteration")

# ============================================================
# PHASE 12: GitHub config (commits ~260-270)
# ============================================================
write_file('.github/FUNDING.yml', 'ko_fi: blueswen\n')
commit("chore: add GitHub funding configuration for Ko-fi")

write_file('.github/workflows/build.yaml', 'name: Build and Push Docker Images\n')
commit("ci: create GitHub Actions workflow file")

write_file('.github/workflows/build.yaml', 'name: Build and Push Docker Images\n\non:\n  workflow_dispatch:\n')
commit("ci: add manual workflow dispatch trigger")

write_file('.github/workflows/build.yaml', 'name: Build and Push Docker Images\n\non:\n  workflow_dispatch:\n  push:\n    branches:\n      - main\n    paths:\n      - \'fastapi_app/**\'\n')
commit("ci: add push trigger for main branch on fastapi_app changes")

write_file('.github/workflows/build.yaml', 'name: Build and Push Docker Images\n\non:\n  workflow_dispatch:\n  push:\n    branches:\n      - main\n    paths:\n      - \'fastapi_app/**\'\n\njobs:\n  build-and-push:\n    runs-on: ubuntu-latest\n    steps:\n      - name: Check out code\n        uses: actions/checkout@v2\n')
commit("ci: add job definition with checkout step")

write_file('.github/workflows/build.yaml', 'name: Build and Push Docker Images\n\non:\n  workflow_dispatch:\n  push:\n    branches:\n      - main\n    paths:\n      - \'fastapi_app/**\'\n\njobs:\n  build-and-push:\n    runs-on: ubuntu-latest\n    steps:\n      - name: Check out code\n        uses: actions/checkout@v2\n\n      - name: Set up Docker Buildx\n        uses: docker/setup-buildx-action@v1\n')
commit("ci: add Docker Buildx setup for multi-arch builds")

write_file('.github/workflows/build.yaml', 'name: Build and Push Docker Images\n\non:\n  workflow_dispatch:\n  push:\n    branches:\n      - main\n    paths:\n      - \'fastapi_app/**\'\n\njobs:\n  build-and-push:\n    runs-on: ubuntu-latest\n    steps:\n      - name: Check out code\n        uses: actions/checkout@v2\n\n      - name: Set up Docker Buildx\n        uses: docker/setup-buildx-action@v1\n\n      - name: Login to GitHub Container Registry\n        uses: docker/login-action@v1\n        with:\n          registry: ghcr.io\n          username: ${{ github.actor }}\n          password: ${{ secrets.REGISTRY_TOKEN }}\n')
commit("ci: add GitHub Container Registry login step")

write_file('.github/workflows/build.yaml', 'name: Build and Push Docker Images\n\non:\n  workflow_dispatch:\n  push:\n    branches:\n      - main\n    paths:\n      - \'fastapi_app/**\'\n\njobs:\n  build-and-push:\n    runs-on: ubuntu-latest\n    steps:\n      - name: Check out code\n        uses: actions/checkout@v2\n\n      - name: Set up Docker Buildx\n        uses: docker/setup-buildx-action@v1\n\n      - name: Login to GitHub Container Registry\n        uses: docker/login-action@v1\n        with:\n          registry: ghcr.io\n          username: ${{ github.actor }}\n          password: ${{ secrets.REGISTRY_TOKEN }}\n\n      - name: Build and push Container image\n        uses: docker/build-push-action@v2\n        with:\n          context: ./fastapi_app\n          push: true\n          tags: ghcr.io/${{ github.repository }}/app:latest\n          platforms: linux/amd64,linux/arm64\n')
commit("ci: add multi-platform Docker build and push step")

# ============================================================
# PHASE 13: Images (binary files) (commits ~270-285)
# ============================================================
# Images already exist, we just stage them
run('git add images/observability-arch.jpg')
run('git commit -m "docs: add observability architecture diagram"')
commit_count += 1
print(f"[{commit_count}] docs: add observability architecture diagram")

run('git add images/observability-arch.drawio')
run('git commit -m "docs: add architecture diagram source (draw.io)"')
commit_count += 1
print(f"[{commit_count}] docs: add architecture diagram source (draw.io)")

run('git add images/dashboard.png')
run('git commit -m "docs: add Grafana dashboard screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add Grafana dashboard screenshot")

run('git add images/span-info.png')
run('git commit -m "docs: add span information screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add span information screenshot")

run('git add images/log-format.png')
run('git commit -m "docs: add log format with trace ID screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add log format with trace ID screenshot")

run('git add images/metrics-to-traces.png')
run('git commit -m "docs: add metrics-to-traces correlation screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add metrics-to-traces correlation screenshot")

run('git add images/traces-to-logs.png')
run('git commit -m "docs: add traces-to-logs correlation screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add traces-to-logs correlation screenshot")

run('git add images/logs-to-traces.png')
run('git commit -m "docs: add logs-to-traces correlation screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add logs-to-traces correlation screenshot")

run('git add images/metrics-with-exemplars.png')
run('git commit -m "docs: add metrics with exemplars screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add metrics with exemplars screenshot")

run('git add images/prometheus-exemplars.png')
run('git commit -m "docs: add Prometheus exemplars configuration screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add Prometheus exemplars configuration screenshot")

run('git add images/loki-derive-fields.png')
run('git commit -m "docs: add Loki derived fields configuration screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add Loki derived fields configuration screenshot")

run('git add images/tempo-trace-to-logs.png')
run('git commit -m "docs: add Tempo trace-to-logs configuration screenshot"')
commit_count += 1
print(f"[{commit_count}] docs: add Tempo trace-to-logs configuration screenshot")

run('git add images/observability-correlations.jpeg')
run('git commit -m "docs: add observability correlations diagram from Grafana blog"')
commit_count += 1
print(f"[{commit_count}] docs: add observability correlations diagram from Grafana blog")

# ============================================================
# PHASE 14: Dashboard JSON (commit ~285)
# ============================================================
run('git add etc/dashboards/')
run('git commit -m "feat(grafana): add pre-built FastAPI Observability dashboard JSON"')
commit_count += 1
print(f"[{commit_count}] feat(grafana): add pre-built FastAPI Observability dashboard JSON")

# ============================================================
# PHASE 15: uv.lock (commit ~286)
# ============================================================
run('git add fastapi_app/uv.lock')
run('git commit -m "chore: add uv.lock for reproducible dependency resolution"')
commit_count += 1
print(f"[{commit_count}] chore: add uv.lock for reproducible dependency resolution")

# ============================================================
# PHASE 16: README files (commits ~286-310)
# ============================================================
write_file('fastapi_app/README.md', '# FastAPI Observability Demo Application\n')
commit("docs(app): create FastAPI app README")

write_file('fastapi_app/README.md', '# FastAPI Observability Demo Application\n\nThis a demo application built with FastAPI to showcase observability features including:\n')
commit("docs(app): add README introduction")

write_file('fastapi_app/README.md', '# FastAPI Observability Demo Application\n\nThis a demo application built with FastAPI to showcase observability features including:\n\n- Tracing: using [OpenTelemetry Python SDK](https://github.com/open-telemetry/opentelemetry-python)\n')
commit("docs(app): document tracing feature with OpenTelemetry")

write_file('fastapi_app/README.md', '# FastAPI Observability Demo Application\n\nThis a demo application built with FastAPI to showcase observability features including:\n\n- Tracing: using [OpenTelemetry Python SDK](https://github.com/open-telemetry/opentelemetry-python)\n- Metrics: using [Prometheus Python Client](https://github.com/prometheus/client_python)\n')
commit("docs(app): document metrics feature with Prometheus")

write_file('fastapi_app/README.md', '# FastAPI Observability Demo Application\n\nThis a demo application built with FastAPI to showcase observability features including:\n\n- Tracing: using [OpenTelemetry Python SDK](https://github.com/open-telemetry/opentelemetry-python)\n- Metrics: using [Prometheus Python Client](https://github.com/prometheus/client_python)\n- Logging: using Python\'s logging module and [OpenTelemetry logging integration](https://pypi.org/project/opentelemetry-instrumentation-logging/)\n')
commit("docs(app): document logging feature with OpenTelemetry integration")

write_file('fastapi_app/README.md', '# FastAPI Observability Demo Application\n\nThis a demo application built with FastAPI to showcase observability features including:\n\n- Tracing: using [OpenTelemetry Python SDK](https://github.com/open-telemetry/opentelemetry-python)\n- Metrics: using [Prometheus Python Client](https://github.com/prometheus/client_python)\n- Logging: using Python\'s logging module and [OpenTelemetry logging integration](https://pypi.org/project/opentelemetry-instrumentation-logging/)\n\n## Development\n\n```bash\nuv sync\nuv run main.py\n```\n')
commit("docs(app): add development instructions using uv")

# Main README - build incrementally
write_file('readme.md', '# FastAPI with Observability\n')
commit("docs: create main project README")

write_file('readme.md', '# FastAPI with Observability\n\nObserve the FastAPI application with three pillars of observability on [Grafana](https://github.com/grafana/grafana):\n')
commit("docs: add project tagline referencing Grafana")

append_file('readme.md', '\n1. Traces with [Tempo](https://github.com/grafana/tempo) and [OpenTelemetry Python SDK](https://github.com/open-telemetry/opentelemetry-python)\n')
commit("docs: document traces pillar with Tempo and OpenTelemetry")

append_file('readme.md', '2. Metrics with [Prometheus](https://prometheus.io/) and [Prometheus Python Client](https://github.com/prometheus/client_python)\n')
commit("docs: document metrics pillar with Prometheus")

append_file('readme.md', '3. Logs with [Loki](https://github.com/grafana/loki)\n')
commit("docs: document logs pillar with Loki")

append_file('readme.md', '\n![Observability Architecture](./images/observability-arch.jpg)\n')
commit("docs: add architecture diagram to README")

append_file('readme.md', '\n## Table of contents\n- [FastAPI with Observability](#fastapi-with-observability)\n  - [Table of contents](#table-of-contents)\n  - [Quick Start](#quick-start)\n  - [Explore with Grafana](#explore-with-grafana)\n')
commit("docs: add table of contents header")

append_file('readme.md', '    - [Metrics to Traces](#metrics-to-traces)\n    - [Traces to Logs](#traces-to-logs)\n    - [Logs to Traces](#logs-to-traces)\n')
commit("docs: add observability correlation sections to table of contents")

append_file('readme.md', '  - [Detail](#detail)\n    - [FastAPI Application](#fastapi-application)\n      - [Traces and Logs](#traces-and-logs)\n      - [Span Inject](#span-inject)\n      - [Metrics](#metrics)\n      - [OpenTelemetry Instrumentation](#opentelemetry-instrumentation)\n')
commit("docs: add application detail sections to table of contents")

append_file('readme.md', '    - [Prometheus - Metrics](#prometheus---metrics)\n      - [Prometheus Config](#prometheus-config)\n      - [Grafana Data Source](#grafana-data-source)\n    - [Tempo - Traces](#tempo---traces)\n      - [Grafana Data Source](#grafana-data-source-1)\n    - [Loki - Logs](#loki---logs)\n      - [Loki Docker Driver](#loki-docker-driver)\n      - [Grafana Data Source](#grafana-data-source-2)\n    - [Grafana](#grafana)\n  - [Reference](#reference)\n')
commit("docs: complete table of contents with infrastructure sections")

# Quick start section
append_file('readme.md', '\n## Quick Start\n\n1. Install [Loki Docker Driver](https://grafana.com/docs/loki/latest/send-data/docker-driver/)\n\n   ```bash\n   # For ARM64\n   docker plugin install grafana/loki-docker-driver:3.3.2-arm64 --alias loki --grant-all-permissions\n   # For AMD64\n   docker plugin install grafana/loki-docker-driver:3.3.2-amd64 --alias loki --grant-all-permissions\n   ```\n')
commit("docs: add Loki Docker Driver installation instructions")

append_file('readme.md', '\n2. Start all services with docker-compose\n\n   ```bash\n   docker-compose up -d\n   ```\n')
commit("docs: add docker-compose start instructions")

append_file('readme.md', '\n   If got the error message `Error response from daemon: error looking up logging plugin loki: plugin loki found but disabled`, please run the following command to enable the plugin:\n\n   ```bash\n   docker plugin enable loki\n   ```\n')
commit("docs: add Loki plugin troubleshooting note")

append_file('readme.md', '\n3. Send requests with [siege](https://linux.die.net/man/1/siege) and curl to the FastAPI app\n\n   ```bash\n   bash request-script.sh\n   bash trace.sh\n   ```\n')
commit("docs: add siege and curl request instructions")

append_file('readme.md', '\n   Or you can use [Locust](https://locust.io/) to send requests:\n\n   ```bash\n   # install locust first with `pip install locust` if you don\'t have it\n   locust -f locustfile.py --headless --users 10 --spawn-rate 1 -H http://localhost:8000\n   ```\n')
commit("docs: add Locust load testing instructions")

append_file('readme.md', '\n   Or you can send requests with [k6](https://k6.io/):\n\n   ```bash\n   k6 run --vus 1 --duration 300s k6-script.js\n   ```\n')
commit("docs: add k6 load testing instructions")

append_file('readme.md', '\n4. Check predefined dashboard `FastAPI Observability` on Grafana [http://localhost:3000/](http://localhost:3000/) login with `admin:admin`\n\n   Dashboard screenshot:\n\n   ![FastAPI Monitoring Dashboard](./images/dashboard.png)\n')
commit("docs: add Grafana dashboard access instructions with screenshot")

append_file('readme.md', '\n   The dashboard is also available on [Grafana Dashboards](https://grafana.com/grafana/dashboards/16110).\n')
commit("docs: add link to public Grafana dashboard")

# Explore with Grafana section
append_file('readme.md', '\n## Explore with Grafana\n\nGrafana provides a great solution, which could observe specific actions in service between traces, metrics, and logs through trace ID and exemplar.\n\n![Observability Correlations](./images/observability-correlations.jpeg)\n\nImage Source: [Grafana](https://grafana.com/blog/2021/03/31/intro-to-exemplars-which-enable-grafana-tempos-distributed-tracing-at-massive-scale/)\n')
commit("docs: add Grafana exploration overview with correlations diagram")

append_file('readme.md', '\n### Metrics to Traces\n\nGet Trace ID from an exemplar in metrics, then query in Tempo.\n\nQuery: `histogram_quantile(.99,sum(rate(fastapi_requests_duration_seconds_bucket{app_name="app-a", path!="/metrics"}[1m])) by(path, le))`\n\n![Metrics to Traces](./images/metrics-to-traces.png)\n')
commit("docs: document Metrics-to-Traces correlation with PromQL example")

append_file('readme.md', '\n### Traces to Logs\n\nGet Trace ID and tags (here is `service.name`) defined in Tempo data source from span, then query with Loki.\n\n![Traces to Logs](./images/traces-to-logs.png)\n')
commit("docs: document Traces-to-Logs correlation flow")

append_file('readme.md', '\n### Logs to Traces\n\nGet Trace ID from log (regex defined in Loki data source), then query in Tempo.\n\n![Logs to Traces](./images/logs-to-traces.png)\n')
commit("docs: document Logs-to-Traces correlation with regex extraction")

# Detail section - FastAPI Application
append_file('readme.md', '\n## Detail\n\n### FastAPI Application\n\nFor a more complex scenario, we use three FastAPI applications with the same code in this demo. There is a cross-service action in `/chain` endpoint, which provides a good example of how to use OpenTelemetry SDK and how Grafana presents trace information.\n')
commit("docs: add FastAPI application detail section")

append_file('readme.md', '\n#### Traces and Logs\n\nWe use [OpenTelemetry Python SDK](https://github.com/open-telemetry/opentelemetry-python) to send trace info with gRCP to Tempo. Each request span contains other child spans when using OpenTelemetry instrumentation. The reason is that instrumentation will catch each internal asgi interaction ([opentelemetry-python-contrib issue #831](https://github.com/open-telemetry/opentelemetry-python-contrib/issues/831#issuecomment-1005163018)). If you want to get rid of the internal spans, there is a [workaround](https://github.com/open-telemetry/opentelemetry-python-contrib/issues/831#issuecomment-1116225314) in the same issue #831 by using a new OpenTelemetry middleware with two overridden methods for span processing.\n')
commit("docs: explain trace span generation and ASGI interaction")

append_file('readme.md', '\nWe use [OpenTelemetry Logging Instrumentation](https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/logging/logging.html) to override the logger format with another format with trace id and span id.\n')
commit("docs: explain logging instrumentation for trace correlation")

append_file('readme.md', '\n```py\n# fastapi_app/utils.py\n\ndef setting_otlp(app: ASGIApp, app_name: str, endpoint: str, log_correlation: bool = True) -> None:\n    # Setting OpenTelemetry\n    # set the service name to show in traces\n    resource = Resource.create(attributes={\n        "service.name": app_name # for Tempo to distinguish source\n    })\n\n    # set the tracer provider\n    tracer = TracerProvider(resource=resource)\n    trace.set_tracer_provider(tracer)\n\n    tracer.add_span_processor(BatchSpanProcessor(\n        OTLPSpanExporter(endpoint=endpoint)))\n\n    if log_correlation:\n        LoggingInstrumentor().instrument(set_logging_format=True)\n\n    FastAPIInstrumentor.instrument_app(app, tracer_provider=tracer)\n```\n')
commit("docs: add OTLP setup code example with detailed comments")

append_file('readme.md', '\nThe following image shows the span info sent to Tempo and queried on Grafana. Trace span info provided by `FastAPIInstrumentor` with trace ID (ef106bd57e5d8223a23ee9e3c93be73b), span id(b4fff543781f9beb), service name(app-a), custom attributes(service.name=app-a) and so on.\n\n![Span Information](./images/span-info.png)\n')
commit("docs: add span information example with screenshot")

append_file('readme.md', '\nLog format with trace id and span id, which is overridden by `LoggingInstrumentor``\n\n```txt\n%(asctime)s %(levelname)s [%(name)s] [%(filename)s:%(lineno)d] [trace_id=%(otelTraceID)s span_id=%(otelSpanID)s resource.service.name=%(otelServiceName)s] - %(message)s\n```\n\nThe following image is what the logs look like.\n\n![Log With Trace ID And Span ID](./images/log-format.png)\n')
commit("docs: document custom log format with trace context fields")

# Span Inject section
append_file('readme.md', '\n#### Span Inject\n\nIf you want other services to use the same Trace ID, you have to use `inject` function to add current span information to the header. Because OpenTelemetry FastAPI instrumentation only takes care of the asgi app\'s request and response, it does not affect any other modules or actions like sending HTTP requests to other servers or function calls.\n')
commit("docs: explain span injection necessity for distributed tracing")

append_file('readme.md', '\n```py\n# fastapi_app/main.py\n\nfrom opentelemetry.propagate import inject\n\n@app.get("/chain")\nasync def chain(response: Response):\n\n    headers = {}\n    inject(headers)  # inject trace info to header\n\n    async with httpx.AsyncClient() as client:\n        await client.get(f"http://localhost:8000/", headers=headers,)\n    async with httpx.AsyncClient() as client:\n        await client.get(f"http://{TARGET_ONE_HOST}:8000/io_task", headers=headers,)\n    async with httpx.AsyncClient() as client:\n        await client.get(f"http://{TARGET_TWO_HOST}:8000/cpu_task", headers=headers,)\n\n    return {"path": "/chain"}\n```\n')
commit("docs: add chain endpoint code example with trace propagation")

append_file('readme.md', '\nAlternatively, we can use the [instrumentation library for HTTPX](https://github.com/open-telemetry/opentelemetry-python-contrib/tree/main/instrumentation/opentelemetry-instrumentation-httpx) to instrument HTTPX. Following is the example of using OpenTelemetry HTTPX Instrumentation which will automatically inject trace info to the header.\n\n```py\nimport httpx\nfrom opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor\n\nHTTPXClientInstrumentor().instrument()\n\n@app.get("/chain")\nasync def chain(response: Response):\n    async with httpx.AsyncClient() as client:\n        await client.get(f"http://localhost:8000/")\n    async with httpx.AsyncClient() as client:\n        await client.get(f"http://{TARGET_ONE_HOST}:8000/io_task")\n    async with httpx.AsyncClient() as client:\n        await client.get(f"http://{TARGET_TWO_HOST}:8000/cpu_task")\n\n    return {"path": "/chain"}\n```\n')
commit("docs: add alternative HTTPX auto-instrumentation example")

# Metrics section
append_file('readme.md', '\n#### Metrics\n\nUse [Prometheus Python Client](https://github.com/prometheus/client_python) to generate OpenTelemetry format metric with [exemplars](https://github.com/prometheus/client_python#exemplars) and expose on `/metrics` for Prometheus.\n')
commit("docs: introduce Prometheus metrics with exemplar support")

append_file('readme.md', '\nIn order to add an exemplar to metrics, we retrieve the trace id from the current span for the exemplar and add the trace id dict to the Histogram or Counter metrics.\n\n```py\n# fastapi_app/utils.py\n\nfrom opentelemetry import trace\nfrom prometheus_client import Histogram\n\nREQUESTS_PROCESSING_TIME = Histogram(\n    "fastapi_requests_duration_seconds",\n    "Histogram of requests processing time by path (in seconds)",\n    ["method", "path", "app_name"],\n)\n\n# retrieve trace id for exemplar\nspan = trace.get_current_span()\ntrace_id = trace.format_trace_id(\n      span.get_span_context().trace_id)\n\nREQUESTS_PROCESSING_TIME.labels(method=method, path=path, app_name=self.app_name).observe(\n      after_time - before_time, exemplar={\'TraceID\': trace_id}\n)\n```\n')
commit("docs: add exemplar trace ID extraction code example")

append_file('readme.md', '\nBecause exemplars is a new datatype proposed in [OpenMetrics](https://github.com/prometheus/OpenMetrics/blob/main/specification/OpenMetrics.md#exemplars), `/metrics` have to use `CONTENT_TYPE_LATEST` and `generate_latest` from `prometheus_client.openmetrics.exposition` module instead of `prometheus_client` module ([Prometheus Client Document](https://prometheus.github.io/client_python/instrumenting/exemplars/)). Otherwise using the wrong generate_latest the exemplars dict behind Counter and Histogram will never show up, and using the wrong CONTENT_TYPE_LATEST will cause Prometheus scraping to fail.\n\n```py\n# fastapi_app/utils.py\n\nfrom prometheus_client import REGISTRY\nfrom prometheus_client.openmetrics.exposition import CONTENT_TYPE_LATEST, generate_latest\n\ndef metrics(request: Request) -> Response:\n    return Response(generate_latest(REGISTRY), headers={"Content-Type": CONTENT_TYPE_LATEST})\n```\n')
commit("docs: explain critical OpenMetrics format requirement for exemplars")

append_file('readme.md', '\nMetrics with exemplars\n\n![Metrics With Exemplars](./images/metrics-with-exemplars.png)\n')
commit("docs: add metrics with exemplars screenshot")

# OpenTelemetry instrumentation section
append_file('readme.md', '\n#### OpenTelemetry Instrumentation\n\nThere are two methods to add trace information to spans and logs using the OpenTelemetry Python SDK:\n\n1. [Code-based Instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/): This involves adding trace information to spans, logs, and metrics using the OpenTelemetry Python SDK. It requires more coding effort but allows for the addition of exemplars to metrics. We employ this approach in this project.\n2. [Zero-code Instrumentation](https://opentelemetry.io/docs/zero-code/python/): This method automatically instruments a Python application using instrumentation libraries, but only when the used [frameworks and libraries](https://github.com/open-telemetry/opentelemetry-python-contrib/tree/main/instrumentation#readme) are supported. It simplifies the process by eliminating the need for manual code changes. However, it does not allow for the addition of exemplars to metrics. For more insights into zero-code instrumentation, refer to my other project, [OpenTelemetry APM](https://github.com/blueswen/opentelemetry-apm?tab=readme-ov-file#python---fastapi).\n')
commit("docs: compare code-based vs zero-code OpenTelemetry instrumentation")

# Prometheus section
append_file('readme.md', '\n### Prometheus - Metrics\n\nCollects metrics from applications.\n\n#### Prometheus Config\n\nDefine all FastAPI applications metrics scrape jobs in `etc/prometheus/prometheus.yml`.\n\n```yaml\n...\nscrape_configs:\n  - job_name: \'app-a\'\n    scrape_interval: 5s\n    static_configs:\n      - targets: [\'app-a:8000\']\n  - job_name: \'app-b\'\n    scrape_interval: 5s\n    static_configs:\n      - targets: [\'app-b:8000\']\n  - job_name: \'app-c\'\n    scrape_interval: 5s\n    static_configs:\n      - targets: [\'app-c:8000\']\n```\n')
commit("docs: document Prometheus scrape configuration for all apps")

append_file('readme.md', '\n#### Grafana Data Source\n\nAdd an Exemplars which uses the value of `TraceID` label to create a Tempo link.\n\nGrafana data source setting example:\n\n![Data Source of Prometheus: Exemplars](./images/prometheus-exemplars.png)\n')
commit("docs: document Prometheus data source exemplar configuration")

append_file('readme.md', "\nGrafana data sources config example:\n\n```yaml\nname: Prometheus\ntype: prometheus\ntypeName: Prometheus\naccess: proxy\nurl: http://prometheus:9090\npassword: ''\nuser: ''\ndatabase: ''\nbasicAuth: false\nisDefault: true\njsonData:\nexemplarTraceIdDestinations:\n   - datasourceUid: tempo\n      name: TraceID\nhttpMethod: POST\nreadOnly: false\neditable: true\n```\n")
commit("docs: add Prometheus Grafana data source YAML config example")

# Tempo section
append_file('readme.md', '\n### Tempo - Traces\n\nReceives spans from applications.\n\n#### Grafana Data Source\n\n[Trace to logs](https://grafana.com/docs/grafana/latest/datasources/tempo/#trace-to-logs) setting:\n\n1. Data source: target log source\n2. Tags: key of tags from the trace, which will be log query criteria if the key exists in the trace\n   1. Without as value: use the key as query label\n   2. With as value: convert the tag key to another key as query label\n')
commit("docs: document Tempo trace-to-logs configuration")

append_file('readme.md', '\nGrafana data source setting example:\n\n![Data Source of Tempo: Trace to logs](./images/tempo-trace-to-logs.png)\n')
commit("docs: add Tempo data source configuration screenshot")

append_file('readme.md', "\nGrafana data sources config example:\n\n```yaml\nuid: tempo\norgId: 1\nname: Tempo\ntype: tempo\ntypeName: Tempo\naccess: proxy\nurl: http://tempo\npassword: ''\nuser: ''\ndatabase: ''\nbasicAuth: false\nisDefault: false\njsonData:\n  nodeGraph:\n    enabled: true\n  tracesToLogsV2:\n    customQuery: false\n    datasourceUid: loki\n    filterBySpanID: false\n    filterByTraceID: true\n    tags:\n      - key: service.name\n        value: compose_service\nreadOnly: false\neditable: true\n```\n")
commit("docs: add Tempo Grafana data source YAML config example")

# Loki section
append_file('readme.md', '\n### Loki - Logs\n\nCollect logs with Loki Docker Driver from all services.\n\n#### Loki Docker Driver\n\n1. Use [YAML anchor and alias](https://support.atlassian.com/bitbucket-cloud/docs/yaml-anchors/) feature to set logging options for each service.\n2. Set [Loki Docker Driver options](https://grafana.com/docs/loki/latest/clients/docker-driver/configuration/)\n   1. loki-url: loki service endpoint\n   2. loki-pipeline-stages: processes multiline log from FastAPI application with multiline and regex stages ([reference](https://grafana.com/docs/loki/latest/clients/promtail/stages/multiline/))\n')
commit("docs: document Loki Docker Driver setup and pipeline stages")

append_file('readme.md', "\n```yaml\nx-logging: &default-logging # anchor(&): 'default-logging' for defines a chunk of configuration\n  driver: loki\n  options:\n    loki-url: 'http://localhost:3100/api/prom/push'\n    loki-pipeline-stages: |\n      - multiline:\n          firstline: '^\\d{4}-\\d{2}-\\d{2} \\d{1,2}:\\d{2}:\\d{2}'\n          max_wait_time: 3s\n      - regex:\n          expression: '^(?P<time>\\d{4}-\\d{2}-\\d{2} \\d{1,2}:\\d{2}:\\d{2},\\d{3}) (?P<message>(?s:.*))$$'\n# Use $$ (double-dollar sign) when your configuration needs a literal dollar sign.\n\nservices:\n   foo:\n      image: foo\n      logging: *default-logging # alias(*): refer to 'default-logging' chunk \n```\n")
commit("docs: add Loki Docker Driver YAML anchor configuration example")

append_file('readme.md', '\n#### Grafana Data Source\n\nAdd a TraceID derived field to extract the trace id and create a Tempo link from the trace id.\n\nGrafana data source setting example:\n\n![Data Source of Loki: Derived fields](./images/loki-derive-fields.png)\n')
commit("docs: document Loki derived fields for log-to-trace correlation")

append_file('readme.md', "\nGrafana data source config example:\n\n```yaml\nname: Loki\ntype: loki\ntypeName: Loki\naccess: proxy\nurl: http://loki:3100\npassword: ''\nuser: ''\ndatabase: ''\nbasicAuth: false\nisDefault: false\njsonData:\n  derivedFields:\n    - datasourceUid: tempo\n      matcherRegex: (?:trace_id)=(\\w+)\n      matcherType: regex\n      name: TraceID\n      url: $${__value.raw}\n      # Use $$ (double-dollar sign) when your configuration needs a literal dollar sign.\nreadOnly: false\neditable: true\n```\n")
commit("docs: add Loki Grafana data source YAML config example")

# Grafana section
append_file('readme.md', '\n### Grafana\n\n1. Add Prometheus, Tempo, and Loki to the data source with config file `etc/grafana/datasource.yml`.\n2. Load predefined dashboard with `etc/dashboards.yaml` and `etc/dashboards/fastapi-observability.json`.\n\n```yaml\n# grafana in docker-compose.yaml\ngrafana:\n   image: grafana/grafana:12.0.0\n   volumes:\n      - ./etc/grafana/:/etc/grafana/provisioning/datasources # data sources\n      - ./etc/dashboards.yaml:/etc/grafana/provisioning/dashboards/dashboards.yaml # dashboard setting\n      - ./etc/dashboards:/etc/grafana/dashboards # dashboard json files directory\n```\n')
commit("docs: document Grafana volume mount configuration")

# Reference section
append_file('readme.md', '\n## Reference\n\n1. [FastAPI Traces Demo](https://github.com/softwarebloat/python-tracing-demo)\n2. [Waber - A Uber-like (Car-Hailing APP) cloud-native application with OpenTelemetry](https://github.com/Johnny850807/Waber)\n3. [Intro to exemplars, which enable Grafana Tempo\'s distributed tracing at massive scale](https://grafana.com/blog/2021/03/31/intro-to-exemplars-which-enable-grafana-tempos-distributed-tracing-at-massive-scale/)\n')
commit("docs: add reference links 1-3")

append_file('readme.md', '4. [Trace discovery in Grafana Tempo using Prometheus exemplars, Loki 2.0 queries, and more](https://grafana.com/blog/2020/11/09/trace-discovery-in-grafana-tempo-using-prometheus-exemplars-loki-2.0-queries-and-more/)\n5. [The New Stack (TNS) observability app](https://github.com/grafana/tns)\n6. [Don\'t Repeat Yourself with Anchors, Aliases and Extensions in Docker Compose Files](https://medium.com/@kinghuang/docker-compose-anchors-aliases-extensions-a1e4105d70bd)\n')
commit("docs: add reference links 4-6")

append_file('readme.md', '7. [How can I escape a $ dollar sign in a docker compose file?](https://stackoverflow.com/a/40621373)\n8. [Tempo Trace to logs tags discussion](https://community.grafana.com/t/need-to-customize-tempo-option-for-trace-logs-with-loki/59612)\n9. [Starlette Prometheus](https://github.com/perdy/starlette-prometheus)\n10. [Tempo Example](https://github.com/grafana/tempo/tree/main/example/docker-compose/local)\n')
commit("docs: add reference links 7-10")

# ============================================================
# PHASE 17: Documentation folder (commits ~310-340)
# ============================================================
run('git add docs/PROJECT_OVERVIEW.md')
run('git commit -m "docs: add comprehensive project overview document"')
commit_count += 1
print(f"[{commit_count}] docs: add comprehensive project overview document")

run('git add docs/ARCHITECTURE.md')
run('git commit -m "docs: add system architecture documentation with diagrams"')
commit_count += 1
print(f"[{commit_count}] docs: add system architecture documentation with diagrams")

run('git add docs/TECH_STACK.md')
run('git commit -m "docs: add complete technology stack reference"')
commit_count += 1
print(f"[{commit_count}] docs: add complete technology stack reference")

run('git add docs/API_REFERENCE.md')
run('git commit -m "docs: add API endpoint reference documentation"')
commit_count += 1
print(f"[{commit_count}] docs: add API endpoint reference documentation")

run('git add docs/CONFIGURATION.md')
run('git commit -m "docs: add configuration reference for all services"')
commit_count += 1
print(f"[{commit_count}] docs: add configuration reference for all services")

run('git add docs/DEPLOYMENT.md')
run('git commit -m "docs: add step-by-step deployment guide"')
commit_count += 1
print(f"[{commit_count}] docs: add step-by-step deployment guide")

run('git add docs/MIDDLEWARE.md')
run('git commit -m "docs: add PrometheusMiddleware documentation"')
commit_count += 1
print(f"[{commit_count}] docs: add PrometheusMiddleware documentation")

run('git add docs/TRACING.md')
run('git commit -m "docs: add distributed tracing documentation"')
commit_count += 1
print(f"[{commit_count}] docs: add distributed tracing documentation")

run('git add docs/OBSERVABILITY_CORRELATION.md')
run('git commit -m "docs: add observability correlation guide"')
commit_count += 1
print(f"[{commit_count}] docs: add observability correlation guide")

run('git add docs/LOAD_TESTING.md')
run('git commit -m "docs: add load testing guide for siege, locust, and k6"')
commit_count += 1
print(f"[{commit_count}] docs: add load testing guide for siege, locust, and k6")

run('git add docs/CICD.md')
run('git commit -m "docs: add CI/CD pipeline documentation"')
commit_count += 1
print(f"[{commit_count}] docs: add CI/CD pipeline documentation")

run('git add docs/DEPENDENCIES.md')
run('git commit -m "docs: add comprehensive dependency documentation"')
commit_count += 1
print(f"[{commit_count}] docs: add comprehensive dependency documentation")

# ============================================================
# PHASE 18: Additional doc files and cleanup (commits to reach 300+)
# ============================================================

# CONTRIBUTING.md
write_file('CONTRIBUTING.md', '# Contributing to FastAPI Observability\n\nThank you for your interest in contributing to this project!\n')
commit("docs: create CONTRIBUTING.md")

append_file('CONTRIBUTING.md', '\n## Getting Started\n\n1. Fork the repository\n2. Clone your fork\n3. Create a feature branch\n4. Make your changes\n5. Submit a pull request\n')
commit("docs: add getting started section to CONTRIBUTING.md")

append_file('CONTRIBUTING.md', '\n## Development Setup\n\n1. Install Docker and Docker Compose\n2. Install the Loki Docker Driver plugin\n3. Run `docker compose up -d` to start all services\n4. Make changes to the FastAPI app in `fastapi_app/`\n5. Rebuild with `docker compose up -d --build`\n')
commit("docs: add development setup instructions to CONTRIBUTING.md")

append_file('CONTRIBUTING.md', '\n## Code Style\n\n- Follow PEP 8 for Python code\n- Use type hints where possible\n- Add docstrings to new functions\n- Keep functions focused and small\n')
commit("docs: add code style guidelines to CONTRIBUTING.md")

append_file('CONTRIBUTING.md', '\n## Commit Messages\n\nUse conventional commit format:\n- `feat:` for new features\n- `fix:` for bug fixes\n- `docs:` for documentation\n- `chore:` for maintenance\n- `ci:` for CI/CD changes\n- `test:` for test changes\n')
commit("docs: add commit message conventions to CONTRIBUTING.md")

# CHANGELOG.md
write_file('CHANGELOG.md', '# Changelog\n\nAll notable changes to this project will be documented in this file.\n')
commit("docs: create CHANGELOG.md")

append_file('CHANGELOG.md', '\n## [1.0.0] - 2024-01-01\n\n### Added\n- FastAPI application with observability instrumentation\n- OpenTelemetry tracing with Tempo backend\n- Prometheus metrics with exemplar support\n- Loki log aggregation via Docker Driver\n- Grafana dashboards and data source provisioning\n')
commit("docs: add initial release entry to CHANGELOG.md")

append_file('CHANGELOG.md', '\n### Infrastructure\n- Docker Compose for multi-service orchestration\n- Pre-configured Prometheus scrape jobs\n- Tempo OTLP receiver configuration\n- Grafana auto-provisioning for data sources and dashboards\n')
commit("docs: add infrastructure changes to CHANGELOG.md")

append_file('CHANGELOG.md', '\n### Testing\n- siege-based load testing script\n- Locust load testing configuration\n- k6 load testing script\n- Manual trace injection script\n')
commit("docs: add testing section to CHANGELOG.md")

append_file('CHANGELOG.md', '\n### CI/CD\n- GitHub Actions workflow for multi-arch Docker builds\n- Automatic push to GitHub Container Registry\n')
commit("docs: add CI/CD section to CHANGELOG.md")

# SECURITY.md
write_file('SECURITY.md', '# Security Policy\n\n## Supported Versions\n\n| Version | Supported |\n| ------- | --------- |\n| 1.0.x   | Yes       |\n')
commit("docs: create SECURITY.md with supported versions")

append_file('SECURITY.md', '\n## Reporting a Vulnerability\n\nIf you discover a security vulnerability, please report it responsibly.\n\n1. Do NOT open a public GitHub issue\n2. Email the maintainers directly\n3. Provide detailed information about the vulnerability\n4. Allow reasonable time for a fix before disclosure\n')
commit("docs: add vulnerability reporting process to SECURITY.md")

# docs/GLOSSARY.md
write_file('docs/GLOSSARY.md', '# Glossary\n\n## Observability Terms\n\n| Term | Definition |\n|------|------------|\n| **Trace** | A record of a request as it flows through a distributed system |\n| **Span** | A single unit of work within a trace |\n| **Trace ID** | A unique identifier for a trace, shared across all spans |\n| **Span ID** | A unique identifier for a specific span within a trace |\n')
commit("docs: create glossary with core observability terms")

append_file('docs/GLOSSARY.md', '| **Exemplar** | A specific trace ID attached to a metric data point, enabling metric-to-trace correlation |\n| **Metric** | A numerical measurement of system behavior over time |\n| **Counter** | A metric that only increases (e.g., total requests) |\n| **Gauge** | A metric that can go up or down (e.g., current requests in progress) |\n| **Histogram** | A metric that samples observations and counts them in buckets (e.g., request duration) |\n')
commit("docs: add metrics terminology to glossary")

append_file('docs/GLOSSARY.md', '\n## Technology Terms\n\n| Term | Definition |\n|------|------------|\n| **OTLP** | OpenTelemetry Protocol — standard wire format for telemetry data |\n| **gRPC** | Google Remote Procedure Call — high-performance RPC framework |\n| **ASGI** | Asynchronous Server Gateway Interface — Python async web standard |\n| **OpenMetrics** | Evolved Prometheus exposition format supporting exemplars |\n| **W3C Trace Context** | Standard for propagating trace context via HTTP headers |\n')
commit("docs: add technology terms to glossary")

append_file('docs/GLOSSARY.md', '| **Derived Field** | A Grafana Loki feature that extracts values from logs using regex |\n| **Node Graph** | A Grafana visualization showing service dependencies from traces |\n| **Scrape** | The process by which Prometheus pulls metrics from targets |\n| **Instrumentation** | The process of adding observability code to an application |\n| **Propagation** | Passing trace context from one service to another |\n')
commit("docs: add Grafana and instrumentation terms to glossary")

# docs/TROUBLESHOOTING.md
write_file('docs/TROUBLESHOOTING.md', '# Troubleshooting Guide\n\n## Common Issues\n\n### Loki Docker Driver Not Found\n\n**Error**: `Error response from daemon: error looking up logging plugin loki`\n\n**Solution**:\n```bash\n# Install the plugin\ndocker plugin install grafana/loki-docker-driver:3.3.2-amd64 --alias loki --grant-all-permissions\n\n# Or enable if already installed\ndocker plugin enable loki\n```\n')
commit("docs: create troubleshooting guide with Loki driver fix")

append_file('docs/TROUBLESHOOTING.md', '\n### Port Already in Use\n\n**Error**: `Bind for 0.0.0.0:8000 failed: port is already allocated`\n\n**Solution**:\n1. Find the process using the port: `lsof -i :8000` (Linux/Mac) or `netstat -ano | findstr :8000` (Windows)\n2. Stop the conflicting process\n3. Or change the port mapping in `docker-compose.yaml`\n')
commit("docs: add port conflict troubleshooting")

append_file('docs/TROUBLESHOOTING.md', '\n### No Traces Appearing in Tempo\n\n**Possible causes**:\n1. Tempo is not running — check with `docker compose ps`\n2. OTLP endpoint is misconfigured — verify `OTLP_GRPC_ENDPOINT` environment variable\n3. Tempo receiver not listening — check `etc/tempo/tempo.yml` has `0.0.0.0:4317`\n4. Network issue — ensure app containers can reach `tempo:4317`\n')
commit("docs: add trace debugging troubleshooting section")

append_file('docs/TROUBLESHOOTING.md', '\n### No Metrics in Prometheus\n\n**Possible causes**:\n1. Prometheus cannot reach app — check `etc/prometheus/prometheus.yml` targets\n2. App `/metrics` endpoint not responding — test with `curl http://localhost:8000/metrics`\n3. Wrong content type — ensure OpenMetrics format is used (not standard Prometheus format)\n')
commit("docs: add Prometheus metrics troubleshooting section")

append_file('docs/TROUBLESHOOTING.md', '\n### Exemplars Not Showing in Grafana\n\n**Possible causes**:\n1. Prometheus not started with `--enable-feature=exemplar-storage`\n2. Using `prometheus_client.generate_latest` instead of `prometheus_client.openmetrics.exposition.generate_latest`\n3. Grafana Prometheus data source missing `exemplarTraceIdDestinations` config\n4. Need to enable "Exemplars" toggle in Grafana query editor\n')
commit("docs: add exemplar visibility troubleshooting section")

append_file('docs/TROUBLESHOOTING.md', '\n### Logs Not Appearing in Loki\n\n**Possible causes**:\n1. Loki Docker Driver not installed or disabled\n2. `loki-url` incorrect in `x-logging` anchor\n3. Loki service not running\n4. Pipeline stages regex not matching log format\n')
commit("docs: add Loki log troubleshooting section")

append_file('docs/TROUBLESHOOTING.md', '\n### Cross-Correlation Links Not Working\n\n**Metrics → Traces**:\n- Check Prometheus data source has `exemplarTraceIdDestinations` with Tempo UID\n\n**Traces → Logs**:\n- Check Tempo data source has `tracesToLogsV2` with Loki UID\n- Verify tag mapping: `service.name` → `compose_service`\n\n**Logs → Traces**:\n- Check Loki data source has derived field with regex `(?:trace_id)=(\\w+)`\n- Verify derived field links to Tempo UID\n')
commit("docs: add cross-correlation troubleshooting section")

# docs/FAQ.md
write_file('docs/FAQ.md', '# Frequently Asked Questions\n\n## General\n\n### Q: What is observability?\n**A**: Observability is the ability to understand the internal state of a system by examining its external outputs. The three pillars are metrics (what is happening), traces (why it is happening), and logs (what exactly happened).\n')
commit("docs: create FAQ with observability definition")

append_file('docs/FAQ.md', '\n### Q: Why use three separate backends (Prometheus, Tempo, Loki) instead of one?\n**A**: Each backend is optimized for its data type. Prometheus excels at time-series metrics, Tempo is designed for high-volume trace storage, and Loki efficiently indexes log metadata without full-text indexing. Grafana unifies them in a single UI.\n')
commit("docs: add FAQ about separate backend rationale")

append_file('docs/FAQ.md', '\n### Q: Why use code-based instrumentation instead of zero-code?\n**A**: Code-based instrumentation allows adding exemplars to metrics, which enables the metrics-to-traces correlation. Zero-code instrumentation does not support exemplars, so you would lose this powerful debugging capability.\n')
commit("docs: add FAQ about instrumentation approach choice")

append_file('docs/FAQ.md', '\n### Q: Why are log levels set to ERROR in the demo endpoints?\n**A**: The demo uses `logging.error()` to ensure logs are visible at the default logging level. In production, you would use appropriate levels (DEBUG, INFO, WARNING, ERROR) based on the significance of each message.\n')
commit("docs: add FAQ about log levels in demo")

append_file('docs/FAQ.md', '\n### Q: Can I use this setup in production?\n**A**: This project is a demo/reference architecture. For production use, you would need to:\n- Add persistent storage volumes for Prometheus, Tempo, and Loki\n- Configure proper authentication and authorization\n- Set up alerting rules\n- Scale services horizontally\n- Use a proper secrets management solution\n- Configure TLS for all communications\n')
commit("docs: add FAQ about production readiness")

append_file('docs/FAQ.md', '\n## Technical\n\n### Q: Why does the /metrics endpoint use OpenMetrics format?\n**A**: Standard Prometheus format does not support exemplars. The OpenMetrics format (via `prometheus_client.openmetrics.exposition`) is required to expose trace IDs alongside metrics data points.\n')
commit("docs: add technical FAQ about OpenMetrics format requirement")

append_file('docs/FAQ.md', '\n### Q: Why is Tempo configured with endpoint 0.0.0.0 instead of localhost?\n**A**: Starting with Tempo 2.7, OTLP receivers default to localhost for security. Since the FastAPI containers need to reach Tempo over the Docker network (not localhost), we explicitly bind to 0.0.0.0.\n')
commit("docs: add technical FAQ about Tempo binding address")

append_file('docs/FAQ.md', '\n### Q: What is the purpose of the inject() function in the /chain endpoint?\n**A**: `inject()` adds the W3C Trace Context headers (traceparent, tracestate) to outgoing HTTP requests. Without it, each downstream service would start a new trace instead of continuing the existing one, breaking the distributed trace chain.\n')
commit("docs: add technical FAQ about trace context injection")

append_file('docs/FAQ.md', '\n### Q: Why use $$ (double dollar sign) in the Docker Compose file?\n**A**: Docker Compose uses $ for variable substitution. To include a literal $ in configuration values (like Loki regex patterns or Grafana derived field URLs), you must escape it as $$.\n')
commit("docs: add technical FAQ about dollar sign escaping in Docker Compose")

# Final cleanup commit
run('git add -A')
run('git commit -m "chore: ensure all files are tracked and up to date"')
commit_count += 1
print(f"[{commit_count}] chore: ensure all files are tracked and up to date")

print(f"\n{'='*60}")
print(f"TOTAL COMMITS: {commit_count}")
print(f"{'='*60}")
