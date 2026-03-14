// Dashboard JavaScript

const translations = {
    ar: {
        appTitle: 'لوحة التحكم - Dashboard',
        appSubtitle: 'عرض وإدارة جميع التقارير',
        homeLink: 'الصفحة الرئيسية',
        statTotalLabel: 'إجمالي التقارير',
        statPendingLabel: 'قيد الانتظار',
        statReviewedLabel: 'تم المراجعة',
        statResolvedLabel: 'تم الحل',
        statArchivedLabel: 'مؤرشف',
        searchPlaceholder: 'بحث في الموقع، الملاحظات، أو الوصف...',
        filterAll: 'الكل',
        filterPending: 'قيد الانتظار',
        filterReviewed: 'تم المراجعة',
        filterResolved: 'تم الحل',
        filterArchived: 'مؤرشف',
        loading: 'جاري التحميل...',
        noReports: 'لا توجد تقارير',
        prevPage: 'السابق',
        nextPage: 'التالي',
        page: 'صفحة',
        of: 'من',
        location: 'الموقع:',
        department: 'الجهة المختصة:',
        suggestedDepartment: 'الاقتراح:',
        notes: 'ملاحظات:',
        date: 'التاريخ:',
        status: 'الحالة:',
        caption: 'الوصف:',
        classifications: 'الكائنات المكتشفة:',
        matchedKeywords: 'الكلمات المطابقة:',
        confidence: 'الثقة',
        changeStatus: 'تغيير الحالة',
        delete: 'حذف',
        close: 'إغلاق',
        noLocation: 'غير محدد',
        noDepartment: 'غير محدد',
        noNotes: 'لا توجد ملاحظات',
        reportId: 'رقم التقرير',
        confirmDelete: 'هل أنت متأكد من حذف هذا التقرير؟',
        errorLoading: 'حدث خطأ أثناء تحميل التقارير',
        copyLocation: 'نسخ الموقع',
        locationCopied: 'تم نسخ الموقع!',
        copyCoordinates: 'نسخ الإحداثيات',
        coordinatesCopied: 'تم نسخ الإحداثيات!'
    },
    en: {
        appTitle: 'Dashboard - Control Panel',
        appSubtitle: 'View and manage all reports',
        homeLink: 'Home',
        statTotalLabel: 'Total Reports',
        statPendingLabel: 'Pending',
        statReviewedLabel: 'Reviewed',
        statResolvedLabel: 'Resolved',
        statArchivedLabel: 'Archived',
        searchPlaceholder: 'Search in location, notes, or caption...',
        filterAll: 'All',
        filterPending: 'Pending',
        filterReviewed: 'Reviewed',
        filterResolved: 'Resolved',
        filterArchived: 'Archived',
        loading: 'Loading...',
        noReports: 'No reports found',
        prevPage: 'Previous',
        nextPage: 'Next',
        page: 'Page',
        of: 'of',
        location: 'Location:',
        department: 'Department:',
        suggestedDepartment: 'Suggested:',
        notes: 'Notes:',
        date: 'Date:',
        status: 'Status:',
        caption: 'Caption:',
        classifications: 'Detected Objects:',
        matchedKeywords: 'Matched Keywords:',
        confidence: 'Confidence',
        changeStatus: 'Change Status',
        delete: 'Delete',
        close: 'Close',
        noLocation: 'Not specified',
        noDepartment: 'Not specified',
        noNotes: 'No notes',
        reportId: 'Report ID',
        confirmDelete: 'Are you sure you want to delete this report?',
        errorLoading: 'Error loading reports',
        copyLocation: 'Copy Location',
        locationCopied: 'Location copied!',
        copyCoordinates: 'Copy Coordinates',
        coordinatesCopied: 'Coordinates copied!'
    }
};

let currentLanguage = 'ar';
let currentPage = 1;
let currentStatus = 'all';
let currentDepartment = 'all';
let currentSearch = '';
let reports = [];

// Department names mapping
const departmentNames = {
    ar: {
        police: 'الشرطة',
        traffic: 'المرور',
        cleaning: 'النظافة (الحي)',
        roads: 'الطرق (الحي)',
        fire: 'الإطفاء',
        electricity: 'كهرباء',
        water: 'مياه',
        sewage: 'صرف صحي',
        environment: 'نظافة وبيئة',
        facilities: 'صيانة مرافق حكومية',
        parks: 'حدائق وأشجار',
        construction: 'بناء مخالف',
        emergency: 'طوارئ عامة'
    },
    en: {
        police: 'Police',
        traffic: 'Traffic',
        cleaning: 'Cleaning (District)',
        roads: 'Roads (District)',
        fire: 'Fire Department',
        electricity: 'Electricity',
        water: 'Water',
        sewage: 'Sewage',
        environment: 'Environment & Cleanliness',
        facilities: 'Government Facilities Maintenance',
        parks: 'Parks & Trees',
        construction: 'Illegal Construction',
        emergency: 'General Emergency'
    }
};

function getDepartmentName(dept, lang) {
    if (!dept) return translations[lang].noDepartment || 'Not specified';
    return departmentNames[lang][dept] || dept;
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    initializeDashboard();
});

// Copy to clipboard function
function copyToClipboard(text, elementId, event) {
    if (event) {
        event.stopPropagation();
    }
    
    // Use modern Clipboard API
    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => {
            showCopyFeedback(elementId);
        }).catch(err => {
            console.error('Failed to copy:', err);
            // Fallback to old method
            fallbackCopyToClipboard(text, elementId);
        });
    } else {
        // Fallback for older browsers
        fallbackCopyToClipboard(text, elementId);
    }
}

function fallbackCopyToClipboard(text, elementId) {
    const textArea = document.createElement('textarea');
    textArea.value = text;
    textArea.style.position = 'fixed';
    textArea.style.left = '-999999px';
    textArea.style.top = '-999999px';
    document.body.appendChild(textArea);
    textArea.focus();
    textArea.select();
    
    try {
        document.execCommand('copy');
        showCopyFeedback(elementId);
    } catch (err) {
        console.error('Fallback copy failed:', err);
    }
    
    document.body.removeChild(textArea);
}

function showCopyFeedback(elementId) {
    const t = translations[currentLanguage];
    const textElement = document.getElementById(elementId + '-text');
    if (textElement) {
        const originalText = textElement.textContent;
        if (elementId.includes('coords') || elementId.includes('coords')) {
            textElement.textContent = t.coordinatesCopied;
        } else {
            textElement.textContent = t.locationCopied;
        }
        textElement.style.color = '#10b981';
        setTimeout(() => {
            textElement.textContent = originalText;
            textElement.style.color = '';
        }, 2000);
    }
}

function initializeDashboard() {
    try {
        setupLanguageSwitcher();
        setupFilters();
        setupSearch();
        setupPagination();
        loadStats();
        loadReports();
    } catch (error) {
        console.error('Error initializing dashboard:', error);
        const container = document.getElementById('reports-container');
        if (container) {
            container.innerHTML = `
                <div class="empty-state">
                    <div class="empty-state-icon">⚠️</div>
                    <div class="empty-state-text">Error initializing dashboard. Please refresh the page.</div>
                </div>
            `;
        }
    }
}

function setupLanguageSwitcher() {
    const langButtons = document.querySelectorAll('.lang-btn');
    langButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const lang = this.dataset.lang;
            updateLanguage(lang);
        });
    });
}

function updateLanguage(lang) {
    currentLanguage = lang;
    const t = translations[lang];
    
    // Update UI text
    document.getElementById('app-title').textContent = t.appTitle;
    document.getElementById('app-subtitle').textContent = t.appSubtitle;
    document.getElementById('home-link').textContent = t.homeLink;
    document.getElementById('stat-total-label').textContent = t.statTotalLabel;
    document.getElementById('stat-pending-label').textContent = t.statPendingLabel;
    document.getElementById('stat-reviewed-label').textContent = t.statReviewedLabel;
    document.getElementById('stat-resolved-label').textContent = t.statResolvedLabel;
    document.getElementById('stat-archived-label').textContent = t.statArchivedLabel;
    document.getElementById('search-input').placeholder = t.searchPlaceholder;
    document.getElementById('filter-all').textContent = t.filterAll;
    document.getElementById('filter-pending').textContent = t.filterPending;
    document.getElementById('filter-reviewed').textContent = t.filterReviewed;
    document.getElementById('filter-resolved').textContent = t.filterResolved;
    document.getElementById('filter-archived').textContent = t.filterArchived;
    const departmentFilterLabel = document.getElementById('department-filter-label');
    if (departmentFilterLabel) departmentFilterLabel.textContent = t.department + ' ';
    const departmentFilterSelect = document.getElementById('department-filter-select');
    if (departmentFilterSelect) {
        departmentFilterSelect.options[0].text = t.filterAll;
        departmentFilterSelect.options[1].text = departmentNames[lang].police;
        departmentFilterSelect.options[2].text = departmentNames[lang].traffic;
        departmentFilterSelect.options[3].text = departmentNames[lang].cleaning;
        departmentFilterSelect.options[4].text = departmentNames[lang].roads;
        departmentFilterSelect.options[5].text = departmentNames[lang].fire;
        departmentFilterSelect.options[6].text = departmentNames[lang].electricity;
        departmentFilterSelect.options[7].text = departmentNames[lang].water;
        departmentFilterSelect.options[8].text = departmentNames[lang].sewage;
        departmentFilterSelect.options[9].text = departmentNames[lang].environment;
        departmentFilterSelect.options[10].text = departmentNames[lang].facilities;
        departmentFilterSelect.options[11].text = departmentNames[lang].parks;
        departmentFilterSelect.options[12].text = departmentNames[lang].construction;
        departmentFilterSelect.options[13].text = departmentNames[lang].emergency;
    }
    document.getElementById('prev-page').textContent = t.prevPage;
    document.getElementById('next-page').textContent = t.nextPage;
    
    // Update direction
    document.documentElement.lang = lang;
    if (lang === 'ar') {
        document.body.setAttribute('dir', 'rtl');
    } else {
        document.body.setAttribute('dir', 'ltr');
    }
    
    // Reload reports to update language
    loadReports();
}

function setupFilters() {
    const filterButtons = document.querySelectorAll('.filter-btn');
    filterButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            filterButtons.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentStatus = this.dataset.status;
            currentPage = 1;
            loadReports();
        });
    });
    
    // Department filter
    const departmentFilter = document.getElementById('department-filter-select');
    if (departmentFilter) {
        departmentFilter.addEventListener('change', function() {
            currentDepartment = this.value;
            currentPage = 1;
            loadReports();
        });
    }
}

function setupSearch() {
    const searchInput = document.getElementById('search-input');
    const searchBtn = document.getElementById('search-btn');
    
    const performSearch = () => {
        currentSearch = searchInput.value.trim();
        currentPage = 1;
        loadReports();
    };
    
    searchBtn.addEventListener('click', performSearch);
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            performSearch();
        }
    });
}

function setupPagination() {
    document.getElementById('prev-page').addEventListener('click', () => {
        if (currentPage > 1) {
            currentPage--;
            loadReports();
        }
    });
    
    document.getElementById('next-page').addEventListener('click', () => {
        currentPage++;
        loadReports();
    });
}

async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('stat-total').textContent = data.stats.total || 0;
            document.getElementById('stat-pending').textContent = data.stats.pending || 0;
            document.getElementById('stat-reviewed').textContent = data.stats.reviewed || 0;
            document.getElementById('stat-resolved').textContent = data.stats.resolved || 0;
            document.getElementById('stat-archived').textContent = data.stats.archived || 0;
        } else {
            console.error('Stats API returned error:', data.error);
        }
    } catch (error) {
        console.error('Error loading stats:', error);
        // Set default values on error
        document.getElementById('stat-total').textContent = '0';
        document.getElementById('stat-pending').textContent = '0';
        document.getElementById('stat-reviewed').textContent = '0';
        document.getElementById('stat-resolved').textContent = '0';
        document.getElementById('stat-archived').textContent = '0';
    }
}

async function loadReports() {
    const container = document.getElementById('reports-container');
    const loading = document.getElementById('loading');
    const pagination = document.getElementById('pagination');
    
    loading.style.display = 'block';
    container.innerHTML = '';
    container.appendChild(loading);
    
    try {
        const params = new URLSearchParams({
            page: currentPage,
            per_page: 20
        });
        
        if (currentStatus !== 'all') {
            params.append('status', currentStatus);
        }
        
        if (currentDepartment !== 'all') {
            params.append('department', currentDepartment);
        }
        
        if (currentSearch) {
            params.append('search', currentSearch);
        }
        
        const response = await fetch(`/api/reports?${params}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        
        if (data.success) {
            reports = data.reports || [];
            displayReports(reports);
            updatePagination(data);
        } else {
            throw new Error(data.error || translations[currentLanguage].errorLoading);
        }
    } catch (error) {
        console.error('Error loading reports:', error);
        const errorMsg = error.message || translations[currentLanguage].errorLoading;
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">⚠️</div>
                <div class="empty-state-text">${errorMsg}</div>
                <p style="margin-top: 10px; font-size: 0.9rem; color: var(--text-secondary);">
                    ${currentLanguage === 'ar' ? 'يرجى التحقق من اتصال الخادم' : 'Please check server connection'}
                </p>
            </div>
        `;
    } finally {
        loading.style.display = 'none';
    }
}

function displayReports(reports) {
    const container = document.getElementById('reports-container');
    const t = translations[currentLanguage];
    
    if (reports.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">📭</div>
                <div class="empty-state-text">${t.noReports}</div>
            </div>
        `;
        return;
    }
    
    container.innerHTML = reports.map(report => {
        const date = new Date(report.created_at);
        const formattedDate = date.toLocaleDateString(currentLanguage === 'ar' ? 'ar-EG' : 'en-US', {
            year: 'numeric',
            month: 'long',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
        
        // Check if report has image
        const hasImage = report.image && report.image !== 'null' && report.image !== '';
        const isTextOnly = !hasImage;
        
        // Format coordinates if available
        let coordinatesText = '';
        if (report.latitude && report.longitude) {
            coordinatesText = `${report.latitude.toFixed(6)}, ${report.longitude.toFixed(6)}`;
        }
        
        return `
            <div class="report-card" data-id="${report.id}">
                ${hasImage ? `
                    <img src="${report.image}" alt="Report image" class="report-image" onclick="showReportDetail(${report.id})">
                ` : `
                    <div class="report-image-placeholder" onclick="showReportDetail(${report.id})">
                        <div class="placeholder-icon">📝</div>
                        <div class="placeholder-text">${currentLanguage === 'ar' ? 'تقرير نصي' : 'Text Report'}</div>
                    </div>
                `}
                <div class="report-content">
                    <div class="report-header">
                        <span class="report-id">#${report.id}</span>
                        <span class="report-status ${report.status}">${getStatusText(report.status)}</span>
                        ${isTextOnly ? `<span class="text-only-badge">${currentLanguage === 'ar' ? 'نصي' : 'Text'}</span>` : ''}
                    </div>
                    <p class="report-caption">${report.caption || report.notes || (currentLanguage === 'ar' ? 'تقرير بدون وصف' : 'No description')}</p>
                    <div class="report-meta">
                        <div class="meta-item">
                            <span class="meta-label">${t.location}</span>
                            <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
                                <span class="meta-value">${report.location || t.noLocation}</span>
                                ${report.location && report.location !== t.noLocation ? `
                                    <button class="copy-btn" onclick="copyToClipboard('${report.location.replace(/'/g, "\\'")}', 'location-${report.id}', event)" title="${t.copyLocation}" style="background: var(--primary-color); color: white; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; font-size: 0.75rem; display: flex; align-items: center; gap: 4px;">
                                        📋 <span id="location-${report.id}-text">${t.copyLocation}</span>
                                    </button>
                                ` : ''}
                            </div>
                            ${coordinatesText ? `
                                <div style="margin-top: 8px; display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
                                    <span class="coordinates-text" style="font-size: 0.85rem; color: var(--text-secondary);">📍 ${coordinatesText}</span>
                                    <button class="copy-btn" onclick="copyToClipboard('${coordinatesText}', 'coords-${report.id}', event)" title="${t.copyCoordinates}" style="background: #6b7280; color: white; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; font-size: 0.75rem; display: flex; align-items: center; gap: 4px;">
                                        📋 <span id="coords-${report.id}-text">${t.copyCoordinates}</span>
                                    </button>
                                </div>
                            ` : ''}
                        </div>
                        <div class="meta-item">
                            <span class="meta-label">${t.department}</span>
                            <span class="meta-value">${getDepartmentName(report.department, currentLanguage)}</span>
                        </div>
                        ${report.suggested_department && report.suggested_department !== report.department ? `
                        <div class="meta-item suggestion-meta">
                            <span class="meta-label">${t.suggestedDepartment || 'Suggested:'}</span>
                            <span class="meta-value suggestion-value">
                                ${getDepartmentName(report.suggested_department, currentLanguage)}
                                ${report.suggestion_confidence ? `<span class="suggestion-confidence-small">(${report.suggestion_confidence}%)</span>` : ''}
                            </span>
                        </div>
                        ` : ''}
                        <div class="meta-item">
                            <span class="meta-label">${t.date}</span>
                            <span class="meta-value">${formattedDate}</span>
                        </div>
                    </div>
                    <div class="report-actions">
                        <button class="action-btn status-btn" onclick="changeStatus(${report.id})">${t.changeStatus}</button>
                        <button class="action-btn delete-btn" onclick="deleteReport(${report.id})">${t.delete}</button>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

function getStatusText(status) {
    const t = translations[currentLanguage];
    const statusMap = {
        'pending': t.filterPending,
        'reviewed': t.filterReviewed,
        'resolved': t.filterResolved,
        'archived': t.filterArchived
    };
    return statusMap[status] || status;
}

function updatePagination(data) {
    const pagination = document.getElementById('pagination');
    const pageInfo = document.getElementById('page-info');
    const prevBtn = document.getElementById('prev-page');
    const nextBtn = document.getElementById('next-page');
    const t = translations[currentLanguage];
    
    if (data.pages <= 1) {
        pagination.style.display = 'none';
        return;
    }
    
    pagination.style.display = 'flex';
    pageInfo.textContent = `${t.page} ${data.page} ${t.of} ${data.pages}`;
    prevBtn.disabled = data.page === 1;
    nextBtn.disabled = data.page === data.pages;
}

async function showReportDetail(reportId) {
    try {
        const response = await fetch(`/api/reports/${reportId}`);
        const data = await response.json();
        
        if (data.success) {
            displayModal(data.report);
        }
    } catch (error) {
        console.error('Error loading report:', error);
        alert(translations[currentLanguage].errorLoading);
    }
}

function displayModal(report) {
    const modal = document.getElementById('report-modal');
    const modalBody = document.getElementById('modal-body');
    const t = translations[currentLanguage];
    
    const date = new Date(report.created_at);
    const formattedDate = date.toLocaleDateString(currentLanguage === 'ar' ? 'ar-EG' : 'en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
    
    // Check if report has image
    const hasImage = report.image && report.image !== 'null' && report.image !== '';
    const isTextOnly = !hasImage;
    
    // Format coordinates if available
    let coordinatesText = '';
    let mapLink = '';
    if (report.latitude && report.longitude) {
        coordinatesText = `${report.latitude.toFixed(6)}, ${report.longitude.toFixed(6)}`;
        mapLink = `https://www.google.com/maps?q=${report.latitude},${report.longitude}`;
    }
    
    modalBody.innerHTML = `
        ${hasImage ? `
            <img src="${report.image}" alt="Report image" class="modal-image">
        ` : `
            <div class="modal-image-placeholder" style="width: 100%; height: 300px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; flex-direction: column; align-items: center; justify-content: center; border-radius: 8px; margin-bottom: 20px;">
                <div style="font-size: 4rem; margin-bottom: 15px;">📝</div>
                <div style="font-size: 1.2rem; color: white; font-weight: 600;">${currentLanguage === 'ar' ? 'تقرير نصي' : 'Text Report'}</div>
            </div>
        `}
        
        <div class="modal-section">
            <h3>${t.reportId}: #${report.id}</h3>
            <p><strong>${t.status}:</strong> <span class="report-status ${report.status}">${getStatusText(report.status)}</span></p>
            <p><strong>${t.date}:</strong> ${formattedDate}</p>
            ${isTextOnly ? `<p><strong>${currentLanguage === 'ar' ? 'نوع التقرير:' : 'Report Type:'}</strong> <span style="color: var(--primary-color); font-weight: 600;">${currentLanguage === 'ar' ? 'تقرير نصي' : 'Text Report'}</span></p>` : ''}
        </div>
        
        <div class="modal-section">
            <h3>${t.caption}</h3>
            <p>${report.caption || report.notes || (currentLanguage === 'ar' ? 'لا يوجد وصف' : 'No description')}</p>
        </div>
        
        ${report.classifications && report.classifications.length > 0 ? `
        <div class="modal-section">
            <h3>${t.classifications}</h3>
            <div class="modal-classifications">
                ${report.classifications.map(c => `
                    <div class="modal-class-item">
                        <span class="modal-class-name">${c.class}</span>
                        <span class="modal-class-confidence">${c.confidence}%</span>
                    </div>
                `).join('')}
            </div>
        </div>
        ` : ''}
        
        <div class="modal-section">
            <h3>${t.location}</h3>
            <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-bottom: 10px;">
                <p style="margin: 0; flex: 1;">${report.location || t.noLocation}</p>
                ${report.location && report.location !== t.noLocation ? `
                    <button class="copy-btn" onclick="copyToClipboard('${report.location.replace(/'/g, "\\'")}', 'modal-location', event)" title="${t.copyLocation}" style="background: var(--primary-color); color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 0.85rem; display: flex; align-items: center; gap: 6px; white-space: nowrap;">
                        📋 <span id="modal-location-text">${t.copyLocation}</span>
                    </button>
                ` : ''}
            </div>
            ${coordinatesText ? `
                <div style="margin-top: 10px;">
                    <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-bottom: 10px;">
                        <strong>${currentLanguage === 'ar' ? 'الإحداثيات:' : 'Coordinates:'}</strong> 
                        <span style="font-family: monospace; background: #f3f4f6; padding: 4px 8px; border-radius: 4px; flex: 1;">${coordinatesText}</span>
                        <button class="copy-btn" onclick="copyToClipboard('${coordinatesText}', 'modal-coords', event)" title="${t.copyCoordinates}" style="background: #6b7280; color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 0.85rem; display: flex; align-items: center; gap: 6px; white-space: nowrap;">
                            📋 <span id="modal-coords-text">${t.copyCoordinates}</span>
                        </button>
                    </div>
                    ${mapLink ? `
                        <p style="margin-top: 10px;">
                            <a href="${mapLink}" target="_blank" style="color: var(--primary-color); text-decoration: none; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
                                📍 ${currentLanguage === 'ar' ? 'عرض على الخريطة' : 'View on Map'}
                            </a>
                        </p>
                    ` : ''}
                </div>
            ` : ''}
        </div>
        
        <div class="modal-section">
            <h3>${t.department}</h3>
            <p>${getDepartmentName(report.department, currentLanguage)}</p>
            ${report.suggested_department ? `
                <p style="margin-top: 10px;">
                    <strong>${t.suggestedDepartment}:</strong> 
                    ${getDepartmentName(report.suggested_department, currentLanguage)}
                    ${report.suggestion_confidence ? ` <span style="color: var(--primary-color); font-weight: 600;">(${report.suggestion_confidence}% ${t.confidence || 'confidence'})</span>` : ''}
                </p>
                ${report.matched_keywords && report.matched_keywords.length > 0 ? `
                    <p style="margin-top: 8px; font-size: 0.9rem; color: var(--text-secondary);">
                        <strong>${t.matchedKeywords || 'Matched Keywords'}:</strong> ${report.matched_keywords.join(', ')}
                    </p>
                ` : ''}
            ` : ''}
        </div>
        
        <div class="modal-section">
            <h3>${t.notes}</h3>
            <p>${report.notes || t.noNotes}</p>
        </div>
        
        ${report.analysis_summary ? `
        <div class="modal-section">
            <h3>${t.analysisSummary || 'Analysis Summary'}</h3>
            <p>${report.analysis_summary}</p>
        </div>
        ` : ''}
    `;
    
    modal.style.display = 'block';
}

// Close modal
document.getElementById('close-modal').addEventListener('click', () => {
    document.getElementById('report-modal').style.display = 'none';
});

window.onclick = function(event) {
    const modal = document.getElementById('report-modal');
    if (event.target === modal) {
        modal.style.display = 'none';
    }
};

async function changeStatus(reportId) {
    const statuses = ['pending', 'reviewed', 'resolved', 'archived'];
    const t = translations[currentLanguage];
    const statusNames = {
        'pending': t.filterPending,
        'reviewed': t.filterReviewed,
        'resolved': t.filterResolved,
        'archived': t.filterArchived
    };
    
    const currentReport = reports.find(r => r.id === reportId);
    const currentIndex = statuses.indexOf(currentReport.status);
    const nextIndex = (currentIndex + 1) % statuses.length;
    const newStatus = statuses[nextIndex];
    
    try {
        const response = await fetch(`/api/reports/${reportId}/status`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ status: newStatus })
        });
        
        const data = await response.json();
        if (data.success) {
            loadReports();
            loadStats();
        }
    } catch (error) {
        console.error('Error updating status:', error);
        alert('Error updating status');
    }
}

async function deleteReport(reportId) {
    const t = translations[currentLanguage];
    if (!confirm(t.confirmDelete)) {
        return;
    }
    
    try {
        const response = await fetch(`/api/reports/${reportId}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        if (data.success) {
            loadReports();
            loadStats();
        }
    } catch (error) {
        console.error('Error deleting report:', error);
        alert('Error deleting report');
    }
}

// Make functions globally accessible
window.showReportDetail = showReportDetail;
window.changeStatus = changeStatus;
window.deleteReport = deleteReport;

