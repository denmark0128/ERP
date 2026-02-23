# ERP Build Progress

## 2026-02-21

### Step 1 - Environment Initialization
- Created Python virtual environment at `.venv`.
- Bootstrapped `pip` successfully inside the virtual environment.

### Step 2 - Project and Module Scaffolding
- Installed core dependencies: Django, DRF, django-filter, psycopg, python-dotenv.
- Initialized Django project with `manage.py` and `config` package.
- Generated module apps under `apps/`: authentication, clients, sales, inventory, finance, audit.

### Step 3 - Architecture-Aligned Backend Foundation
- Updated Django settings for:
	- Environment variable loading (`.env`) and secure defaults.
	- PostgreSQL-first database configuration.
	- DRF defaults (auth, permissions, pagination, filtering).
	- Custom user model (`AUTH_USER_MODEL = authentication.User`).
- Added versioned API routing (`/api/v1/...`) with module URL includes.
- Fixed app config package paths to `apps.<module>` with explicit module labels.

### Step 4 - Initial Domain Models Implemented
- `authentication`: custom UUID-based `User` model.
- `clients`: `Client`, `ClientContact`.
- `sales`: `SalesOrder`, `SalesOrderLine`.
- `inventory`: `Product`, `Warehouse`, `StockLedger` with quantity constraint.
- `finance`: `Account`, `JournalEntry`, `JournalLine` with debit/credit constraint.
- `audit`: append-style `AuditEvent` with operational indexes.

### Step 5 - API Module Health Endpoints
- Added authenticated status endpoints per module:
	- `/api/v1/auth/status/`
	- `/api/v1/clients/status/`
	- `/api/v1/sales/status/`
	- `/api/v1/inventory/status/`
	- `/api/v1/finance/status/`
	- `/api/v1/audit/status/`

### Step 6 - Repository Baseline Files
- Added `requirements.txt` with pinned versions.
- Added `.env.example` for runtime configuration.
- Added `.gitignore` for Python/Django local artifacts.

### Step 7 - Migration and Validation
- Fixed Django 6 model constraint syntax (`CheckConstraint(condition=...)`).
- Generated initial migrations for all ERP modules.
- Ran Django system checks successfully using temporary SQLite env overrides for local validation.
- Kept PostgreSQL as the default database configuration in settings.

### Step 8 - Web/API Route Separation
- Split module routing into:
	- `api_urls.py` for REST endpoints under `/api/v1/...`
	- `urls.py` for Django template web pages.
- Added project-level web routing with dashboard entry page in `config/web_urls.py`.

### Step 9 - Service Layer Implementation
- Added application services with transaction boundaries and business rules:
	- `apps/sales/services.py` (`SalesOrderService`)
	- `apps/inventory/services.py` (`InventoryService`)
	- `apps/finance/services.py` (`JournalService`)
	- `apps/audit/services.py` (`AuditService`)

### Step 10 - Admin Configuration
- Registered all domain models in Django admin with operational filters/search.
- Added inline line-item management for:
	- `SalesOrder` → `SalesOrderLine`
	- `JournalEntry` → `JournalLine`

### Step 11 - Django Template Web Layer
- Added web dashboard and module landing pages using Django templates:
	- `templates/base.html`
	- `templates/dashboard.html`
	- `templates/<module>/index.html` for authentication, clients, sales, inventory, finance, audit.
- Added module web views and URL routes for template rendering.
- Added project-level web routing in `config/web_urls.py`.

### Step 12 - URL Architecture Refinement
- Moved API status routes to dedicated `api_urls.py` files per module.
- Preserved versioned API namespace under `/api/v1/...`.
- Kept web routes on root module paths (`/sales/`, `/inventory/`, etc.).

### Step 13 - Full Template Implementation
- Upgraded `config/views.py` dashboard to include cross-module KPIs and recent operational records.
- Enhanced each module web view (`authentication`, `clients`, `sales`, `inventory`, `finance`, `audit`) with context data for:
	- KPI cards
	- Recent data tables
	- Operational summaries
- Reworked shared template base (`templates/base.html`) with reusable table/badge/grid styling.
- Replaced module placeholder templates with full data-driven dashboard pages.

### Step 14 - SQLite-First Local Runtime
- Switched database defaults in `config/settings.py` to SQLite-first for local development.
- Added local `.env` with SQLite settings to remove startup blocking on PostgreSQL.
- Updated `.env.example` to document SQLite default and PostgreSQL production override.
- Applied migrations successfully on SQLite and validated with `manage.py check`.

### Step 15 - CRUD Expansion and Sidebar Navigation
- Implemented full web CRUD flow for **Clients**:
	- Backend: `apps/clients/forms.py`, CRUD generic views and URL routes.
	- Templates: list/create-edit/delete confirmation pages.
- Implemented full web CRUD flow for **Products** in Inventory:
	- Backend: `apps/inventory/forms.py`, CRUD generic views and URL routes.
	- Templates: list/create-edit/delete confirmation pages.
- Updated module dashboards (`clients`, `inventory`) with direct CRUD links.
- Converted top navbar to a **left sidebar** in `templates/base.html`.
- Added reusable form/button styling in shared base template for CRUD pages.

### Step 16 - Sales and Finance CRUD
- Implemented Sales Order header CRUD:
	- Backend: `apps/sales/forms.py`, CRUD generic views, and route wiring.
	- Templates: `sales/order_list.html`, `sales/order_form.html`, `sales/order_confirm_delete.html`.
- Implemented Journal Entry header CRUD:
	- Backend: `apps/finance/forms.py`, CRUD generic views, and route wiring.
	- Templates: `finance/journal_list.html`, `finance/journal_form.html`, `finance/journal_confirm_delete.html`.
- Updated module dashboards (`sales`, `finance`) with direct CRUD links.
- Validated with `manage.py check` successfully.

### Step 17 - Product Categories + Workforce/Payroll Module
- Added `Category` model to inventory and linked it to `Product`.
- Added full Category CRUD (views, routes, templates, admin registration).
- Created new `workforce` module with production-style structure:
	- Models: `Branch`, `Employee`, `Payroll` (with net pay calculation + constraints).
	- CRUD backend: forms, views, urls, admin.
	- Templates: module dashboard + full CRUD pages for branches, employees, payrolls.
- Wired module into:
	- `INSTALLED_APPS`
	- versioned API router (`/api/v1/workforce/status/`)
	- web routing (`/workforce/...`)
	- sidebar navigation

### Step 18 - CRUD Button UX Standardization
- Standardized CRUD actions across modules into button-style controls (`Add`, `Edit`, `Delete`, `Cancel`).
- Updated shared base template with reusable `.btn` styles (`primary`, `secondary`, `danger`).
- Updated module dashboards to expose direct manage buttons (clients, inventory categories/products, sales orders, finance journals, workforce).

### Step 19 - Migration and Validation
- Generated and applied migrations:
	- `inventory.0002_category_product_category`
	- `workforce.0001_initial`
- Verified framework integrity with `manage.py check` (no issues).

### Step 20 - Department Refactor (No Branch)
- Refactored workforce domain from **Branch** to **Department**:
	- Model rename + employee FK rename (`branch` → `department`).
	- Updated forms, admin, views, URLs, and templates to Department-only wording.
- Added migration `workforce.0002_rename_branch_department` and applied it successfully.

### Step 21 - Auth + Company Profile UI
- Added built-in authentication web routes via `django.contrib.auth.urls`.
- Added login template at `templates/registration/login.html`.
- Enhanced sidebar with:
	- Company profile card (with avatar placeholder / profile picture style block).
	- User auth status card (login button when guest, username + logout when signed in).
- Updated authentication module page with direct sign-in/auth status action.

### Step 22 - Remove API Health Endpoint Text from UI
- Removed all "API health endpoint" description lines from module landing templates.
- Kept API endpoints operational in backend routing while simplifying user-facing pages.

### Step 23 - Validation
- Ran migrations and verified:
	- `workforce.0002_rename_branch_department` applied.
- Ran `manage.py check` with no issues.

### Step 24 - Company Registration + Profile Images
- Added multi-tenant style identity models in authentication:
	- `Company` (with logo image upload)
	- `UserProfile` (with avatar image, role, and company linkage)
- Implemented company registration flow:
	- Route: `/authentication/register-company/`
	- Creates company + initial owner user and signs user in.
- Implemented profile settings flow:
	- Route: `/authentication/profile-settings/`
	- Updates user avatar and company profile/logo.
- Added auth templates:
	- `templates/authentication/register_company.html`
	- `templates/authentication/profile_settings.html`
- Enabled Django auth URL routes and custom login template:
	- `templates/registration/login.html`

### Step 25 - Sidebar Avatar/Logo and Media Support
- Replaced placeholder sidebar profile blocks with real uploaded images where available.
- Added safe sidebar context processor for current user profile/company info.
- Added media configuration:
	- `MEDIA_URL`, `MEDIA_ROOT`
	- debug media serving in `config/urls.py`
- Added image dependency (`pillow`) to requirements.

### Step 26 - Migration and Validation
- Generated and applied migration:
	- `authentication.0002_company_userprofile`
- Verified framework integrity with `manage.py check` (no issues).

### Step 27 - Dashboard Authentication Guard
- Protected dashboard route with authentication using `LoginRequiredMixin` in `config/views.py`.
- Unauthenticated users are now redirected to `/accounts/login/` before viewing dashboard.
- Verified with `manage.py check` (no issues).

### Step 28 - Whole App Authentication Gate
- Added global middleware (`config/middleware.py`) to require login across the web app, not just dashboard.
- Public exceptions are explicitly allowed for:
	- `/accounts/login/`
	- `/accounts/logout/`
	- `/authentication/register-company/`
	- `/admin/`, `/static/`, `/media/`, `/api/`
- Added auth settings:
	- `LOGIN_URL = '/accounts/login/'`
	- `LOGIN_REDIRECT_URL = '/'`

### Step 29 - Auth Page Enhancement
- Updated login page (`templates/registration/login.html`) into a clear authentication page.
- Added direct `Register Company` action from login page.
- Verified with `manage.py check` (no issues).

### Step 30 - Login Layout Cleanup
- Updated shared base template to hide sidebar on `/accounts/login/`.
- Login page now renders in a simplified layout without the left navigation panel.
- Verified with `manage.py check` (no issues).

### Step 31 - TemplateSyntaxError Fix + Register Page Layout
- Fixed `TemplateSyntaxError` caused by duplicate `{% block content %}` in `templates/base.html`.
- Refactored base layout to keep **one** content block and conditionally render the sidebar.
- Sidebar is now hidden for both:
	- `/accounts/login/`
	- `/authentication/register-company/`
- Verified with `manage.py check` (no issues).

### Step 32 - Form Alignment + Auth/Onboarding Centering
- Standardized form layout globally in `templates/base.html`:
	- Labels aligned consistently above inputs.
	- Inputs/selects/textarea set to full, consistent width.
	- Checkbox/radio sizing corrected.
- Added centered auth-shell layout for:
	- `/accounts/login/`
	- `/authentication/register-company/`
- Kept sidebar-enabled layout for all other authenticated app pages.
- Verified with `manage.py check` (no issues).

### Step 33 - Top-Right User Profile Menu + Settings
- Moved user profile controls to a top-right account menu on app pages.
- Added quick actions in the menu:
	- Profile Settings
	- Change Password
	- Logout
- Expanded profile settings to support:
	- Name + email updates
	- Avatar upload
	- Company profile edits
- Added dedicated password-change templates:
	- `registration/password_change_form.html`
	- `registration/password_change_done.html`
- Verified with `manage.py check` (no issues).

### Step 34 - Modal-Based Profile Editing + Dropdown Overflow Fix
- Reworked profile settings UX so each section has its own pencil edit action opening a modal:
	- Account Information modal
	- Avatar modal
	- Company Profile modal
- Implemented section-based save logic in `ProfileSettingsView` using a hidden `section` field.
- Removed single global "Save Changes" flow and replaced with per-section save actions.
- Fixed top-right profile dropdown overflow by tightening panel width/box sizing and button margins.
- Verified with `manage.py check` (no issues).

### Step 35 - Tailwind + Modern Font + Dark Mode
- Integrated Tailwind CSS via CDN in `templates/base.html` for utility styling support.
- Switched app typography to a modern font stack using **Inter**.
- Implemented persistent dark mode with theme toggle and `localStorage`:
	- Toggle available on app pages and auth/onboarding pages.
	- Theme state persists between page loads.
- Refactored base color styling to variable-driven theme tokens for light/dark consistency.
- Verified with `manage.py check` (no issues).

### Step 36 - Company Profile Click-Through + Location Fields
- Made sidebar **Company Profile** card clickable to deep-link into company editing:
	- Link target: `/authentication/profile-settings/?open=company`
	- Company edit modal now auto-opens when arriving via query param.
- Extended company data model with new fields:
	- `city`
	- `region`
- Updated authentication forms and registration flow to support the new fields:
	- `CompanyRegistrationForm` includes `company_city` and `company_region`.
	- `CompanyProfileForm` now edits `address`, `city`, and `region`.
- Updated profile settings UI to display company address, city, and region.
- Added migration: `authentication.0003_company_city_company_region`.

### Step 37 - Global Sortable + Searchable Tables (Alpine.js)
- Integrated Alpine.js in shared layout (`templates/base.html`).
- Implemented global table enhancement that auto-applies to all rendered `<table>` elements:
	- Search box added above each table.
	- Clickable sortable headers with ascending/descending indicators.
	- Sorting supports numeric, date-like, and text values.
	- Search works with sorted state and filters row visibility in-place.
- Kept implementation centralized to avoid per-template duplication.

### Step 38 - Table UX Polish + Export Actions
- Fixed sortable header width shift by reserving indicator space in table headers.
- Improved search input styling:
	- Added left icon.
	- Added additional left padding for clearer text alignment.
- Added per-table export actions in shared table tools:
	- Export CSV
	- Export Excel (`.xls`)
- Export output uses current visible rows (respects active search filter).

### Step 39 - Subtle Export UI + Profile Click + Image Drag & Drop
- Replaced table export actions with a single subtle **Export** control and compact CSV/Excel menu.
- Updated sidebar Company Profile click behavior to open user profile settings directly.
- Added global drag-and-drop support for image file inputs (logo/avatar/image fields):
	- Drop image onto dropzone or click dropzone to open file picker.
	- Selected file name shown immediately.

### Step 40 - Workforce Attendance + Full Payroll Deductions
- Added `Attendance` model for daily employee timekeeping with:
	- status (`present`, `absent`, `leave`)
	- schedule/clock fields
	- auto-tracked `late_minutes` and `undertime_minutes`
	- per-employee, per-date uniqueness constraint
- Extended `Payroll` model with full deduction breakdown:
	- `absent_days`, `late_minutes`, `undertime_minutes`
	- `late_deduction`, `undertime_deduction`, `absent_deduction`
	- `other_deductions`, `additions`, computed `deductions`, and `net_pay`
- Implemented payroll computation service (`apps/workforce/services.py`) to calculate deductions from attendance records by payroll period.
- Added full Attendance web CRUD flow:
	- Backend: forms, views, urls
	- Templates: list/create-edit/delete confirmation pages
- Updated workforce dashboard and payroll list UI to show attendance metrics and detailed payroll deduction outputs.
- Registered Attendance in Django admin and expanded Payroll admin columns.
- Generated and applied migration:
	- `workforce.0003_attendance_payroll_absent_days_and_more`
- Verified framework integrity with `manage.py check` (no issues).

### Step 41 - Full Module Test Suite
- Replaced placeholder module tests with real coverage for:
	- `authentication`, `clients`, `sales`, `inventory`, `finance`, `audit`, `workforce`
- Added API status endpoint tests across all modules under `/api/v1/.../status/`.
- Added core domain tests per module including:
	- model string representations and key model constraints
	- service-layer business rules (`SalesOrderService`, `JournalService`, `PayrollComputationService`)
	- workforce attendance lateness/undertime calculation behavior
- Added new test file:
	- `apps/workforce/tests.py`
- Executed full test run successfully:
	- `manage.py test` → **17 tests passed**.

### Step 42 - HR-First Employee Profile Expansion
- Expanded `workforce.Employee` to support richer HR management data:
	- `job_title`
	- `employment_status` (`Active`, `Probation`, `Resigned`, `Terminated`)
	- `manager` (self-referential reporting line)
	- `emergency_contact_name`
	- `emergency_contact_phone`
- Updated workforce Employee CRUD form to capture all new HR profile fields.
- Updated workforce Employee list page to show job title, status, manager, and emergency contact details.
- Updated Django admin Employee configuration to filter/search by HR profile fields.
- Generated and applied migration:
	- `workforce.0004_employee_emergency_contact_name_and_more`
- Validation completed successfully:
	- `manage.py check` (no issues)
	- `manage.py test apps.workforce` (3 passed)
	- `manage.py test` (17 passed)

### Step 43 - Employee Tenure Tracking (Years/Months/Days)
- Added automatic tenure computation on `workforce.Employee` from `hire_date`:
	- `tenure_breakdown` (`years`, `months`, `days`)
	- `tenure_display` formatted as `Xy Xm Xd`
- Updated workforce employee list table to show a new **Tenure** column beside hire date.
- Added workforce test coverage for tenure formatting:
	- `test_employee_tenure_display_for_today_hire_date`
- Validation completed:
	- `manage.py check` (no issues)
	- `manage.py test apps.workforce` (4 passed)

### Step 44 - Sidebar Collapse + Wide Table Readability
- Added a collapsible left sidebar in shared layout (`templates/base.html`) with:
	- topbar toggle button (`Collapse`/`Expand`)
	- persisted state using `localStorage` (`erp-sidebar-collapsed`)
	- compact collapsed navigation labels (short module codes)
- Improved wide-table usability globally by wrapping all tables in horizontal scroll containers.
- Updated table cell behavior to avoid compressed columns by keeping cell content on one line and allowing horizontal scroll.
- Validation completed:
	- `manage.py check` (no issues)
	- `manage.py test apps.workforce` (4 passed)

### Step 45 - Employee Schedule Settings (Mon-Sun, Variable Times)
- Added new `EmployeeSchedule` model in workforce for per-employee weekly schedule settings:
	- weekday (`Monday` to `Sunday`)
	- `scheduled_start`, `scheduled_end`
	- `is_day_off`
- Added validation rules for schedules:
	- start/end required for working days
	- end time must be later than start time
	- one schedule per employee per weekday (unique constraint)
- Added full Schedule CRUD flow in workforce:
	- backend forms/views/routes/admin
	- templates: `schedule_list`, `schedule_form`, `schedule_confirm_delete`
	- dashboard quick action and schedule KPI/recent table
- Integrated schedules with attendance processing:
	- attendance creation now auto-applies configured schedule for the selected employee/date
	- day-off schedule auto-sets attendance status to `leave`
	- late/undertime calculations now use configured schedule times
- Generated and applied migration:
	- `workforce.0005_alter_attendance_scheduled_end_and_more`
- Added/updated workforce tests for schedule validation and attendance schedule auto-application.
- Validation completed:
	- `manage.py check` (no issues)
	- `manage.py test apps.workforce` (6 passed)

### Next
- Apply migrations against the target PostgreSQL instance.
- Continue CRUD implementation for Audit views and Sales/Finance line-item workflows.
