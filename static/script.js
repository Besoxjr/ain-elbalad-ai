// Language translations
const translations = {
    ar: {
        appTitle: 'عين البلد',
        appSubtitle: 'تطبيق تحليل الصور بالذكاء الاصطناعي',
        uploadText: 'اضغط أو اسحب الصورة هنا للتحميل (اختياري)',
        uploadHint: 'PNG, JPG, JPEG حتى 16MB - أو اتركه فارغاً وأرسل تقرير نصي فقط',
        locationLabel: 'الموقع:',
        locationPlaceholder: 'أدخل موقع المشكلة',
        locationHint: 'أو اختر الموقع من الخريطة أدناه',
        mapLabel: 'اختر الموقع على الخريطة:',
        mapSearchPlaceholder: 'ابحث عن مكان...',
        searchButton: 'بحث',
        coordinatesDisplay: 'الإحداثيات: غير محدد',
        notesLabel: 'ملاحظات إضافية:',
        notesHint: 'سيتم تحديد الجهة المختصة تلقائياً بناءً على تحليل الصورة والملاحظات',
        notesPlaceholder: 'أدخل أي تفاصيل إضافية أو اضغط على الميكروفون للتحدث',
        voiceButtonTitle: 'التحدث بدلاً من الكتابة',
        voiceListening: 'جاري الاستماع...',
        voiceError: 'خطأ في التعرف على الصوت',
        voiceNotSupported: 'المتصفح لا يدعم التعرف على الصوت',
        voicePermissionDenied: 'تم رفض إذن الميكروفون',
        analyzeText: 'إرسال التقرير',
        resultTitle: 'نتائج التحليل',
        captionTitle: 'الوصف التلقائي:',
        analysisTitle: 'تحليل الكائنات المكتشفة:',
        highConfTitle: 'كائنات عالية الثقة (70% وأكثر):',
        moderateConfTitle: 'كائنات متوسطة الثقة (50% - 70%):',
        noHighConfidence: 'لا توجد كائنات بثقة عالية (70% وأكثر)',
        noModerateConfidence: 'لا توجد كائنات بثقة متوسطة (50% - 70%)',
        confidenceExplanation: 'الثقة تعني مدى تأكد النموذج من صحة التصنيف',
        peopleTitle: 'الأشخاص:',
        toolsTitle: 'الأدوات:',
        objectsTitle: 'الكائنات:',
        detailedTitle: 'تحليل تفصيلي:',
        locationLabelResult: 'الموقع:',
        departmentLabelResult: 'الجهة المختصة:',
        notesLabelResult: 'ملاحظات:',
        timestampLabel: 'الوقت:',
        noDepartment: 'غير محدد',
        newAnalysisText: 'تحليل جديد',
        dashboardLink: 'لوحة التحكم',
        viewDashboard: 'عرض جميع التقارير',
        noImageError: 'الرجاء إدخال ملاحظات على الأقل إذا لم تقم برفع صورة',
        analyzingText: 'جاري المعالجة...',
        errorText: 'حدث خطأ أثناء التحليل',
        noLocation: 'غير محدد',
        noNotes: 'لا توجد ملاحظات',
        reportSaved: 'تم حفظ التقرير بنجاح',
        suggestionTitle: 'الجهة المختصة المحددة:',
        suggestionHint: 'تم تحديد هذه الجهة تلقائياً بناءً على تحليل الصورة والملاحظات',
        matchedKeywords: 'الكلمات المطابقة:',
        autoAssigned: 'تم التحديد تلقائياً',
        noSuggestion: 'لا يوجد اقتراح متاح',
        confidence: 'الثقة'
    },
    en: {
        appTitle: 'AIN AL BALAD',
        appSubtitle: 'AI-Powered Image Analysis Application',
        uploadText: 'Click or drag image here to upload (optional)',
        uploadHint: 'PNG, JPG, JPEG up to 16MB - or leave empty to submit text-only report',
        locationLabel: 'Location:',
        locationPlaceholder: 'Enter issue location',
        locationHint: 'Or select location from map below',
        mapLabel: 'Select Location on Map:',
        mapSearchPlaceholder: 'Search for a place...',
        searchButton: 'Search',
        coordinatesDisplay: 'Coordinates: Not set',
        notesLabel: 'Additional Notes:',
        notesHint: 'The responsible department will be automatically determined based on image analysis and your notes',
        notesPlaceholder: 'Enter any additional details or click microphone to speak',
        voiceButtonTitle: 'Speak instead of typing',
        voiceListening: 'Listening...',
        voiceError: 'Speech recognition error',
        voiceNotSupported: 'Browser does not support speech recognition',
        voicePermissionDenied: 'Microphone permission denied',
        analyzeText: 'Submit Report',
        resultTitle: 'Analysis Results',
        captionTitle: 'Auto-Generated Caption:',
        analysisTitle: 'Detected Objects Analysis:',
        highConfTitle: 'High Confidence Objects (70%+):',
        moderateConfTitle: 'Moderate Confidence Objects (50%-70%):',
        noHighConfidence: 'No high confidence objects (70%+) found',
        noModerateConfidence: 'No moderate confidence objects (50%-70%) found',
        confidenceExplanation: 'Confidence indicates how certain the model is about the classification',
        peopleTitle: 'People:',
        toolsTitle: 'Tools:',
        objectsTitle: 'Objects:',
        detailedTitle: 'Detailed Analysis:',
        locationLabelResult: 'Location:',
        departmentLabelResult: 'Department:',
        notesLabelResult: 'Notes:',
        timestampLabel: 'Time:',
        noDepartment: 'Not specified',
        newAnalysisText: 'New Analysis',
        dashboardLink: 'Dashboard',
        viewDashboard: 'View All Reports',
        noImageError: 'Please enter notes at least if no image is uploaded',
        analyzingText: 'Processing...',
        errorText: 'An error occurred during analysis',
        noLocation: 'Not specified',
        noNotes: 'No notes',
        reportSaved: 'Report saved successfully',
        suggestionTitle: 'Assigned Department:',
        suggestionHint: 'This department was automatically determined based on image analysis and your notes',
        matchedKeywords: 'Matched Keywords:',
        autoAssigned: 'Automatically Assigned',
        noSuggestion: 'No suggestion available',
        confidence: 'Confidence'
    }
};

let currentLanguage = 'ar';
let selectedImage = null;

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

function updateDepartmentOptions(select, lang) {
    const options = select.options;
    options[1].text = departmentNames[lang].police;
    options[2].text = departmentNames[lang].traffic;
    options[3].text = departmentNames[lang].cleaning;
    options[4].text = departmentNames[lang].roads;
    options[5].text = departmentNames[lang].fire;
}

function getDepartmentName(dept, lang) {
    if (!dept) return translations[lang].noDepartment;
    return departmentNames[lang][dept] || dept;
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

// Google Maps variables
let map;
let marker;
let geocoder;
let placesService;
let autocomplete;

// Initialize Google Maps
function initMap() {
    try {
        // Check if Google Maps API is loaded
        if (typeof google === 'undefined' || !google.maps) {
            showMapError('Google Maps API not loaded. Please check your API key.');
            return;
        }
        
        // Default center (Cairo, Egypt)
        const defaultCenter = { lat: 30.0444, lng: 31.2357 };
        
        const mapElement = document.getElementById('map');
        if (!mapElement) {
            return;
        }
        
        map = new google.maps.Map(mapElement, {
            center: defaultCenter,
            zoom: 12,
            mapTypeControl: true,
            streetViewControl: true,
            fullscreenControl: true
        });
        
        geocoder = new google.maps.Geocoder();
        
        // Initialize Places Service if available
        try {
            if (google.maps.places) {
                placesService = new google.maps.places.PlacesService(map);
            }
        } catch (e) {
            console.warn('Places Service not available:', e);
        }
        
        // Initialize Places Autocomplete for search input
        const searchInput = document.getElementById('map-search-input');
        if (searchInput) {
            try {
                if (google.maps.places && google.maps.places.Autocomplete) {
                    autocomplete = new google.maps.places.Autocomplete(searchInput, {
                        types: ['geocode', 'establishment'],
                        componentRestrictions: { country: 'eg' }, // Restrict to Egypt
                        fields: ['geometry', 'formatted_address', 'name']
                    });
                    
                    autocomplete.addListener('place_changed', function() {
                        const place = autocomplete.getPlace();
                        if (place.geometry) {
                            const location = place.geometry.location;
                            map.setCenter(location);
                            map.setZoom(15);
                            marker.setPosition(location);
                            updateCoordinates(location);
                            
                            // Update location input with formatted address
                            const locationInput = document.getElementById('location-input');
                            if (locationInput) {
                                locationInput.value = place.formatted_address || place.name;
                            }
                        }
                    });
                    console.log('Places Autocomplete initialized successfully');
                } else {
                    console.warn('Places Autocomplete not available - using geocoding only');
                }
            } catch (e) {
                console.error('Error initializing Places Autocomplete:', e);
                // Search will still work with geocoding
            }
        }
        
        // Add marker that can be dragged
        marker = new google.maps.Marker({
            map: map,
            position: defaultCenter,
            draggable: true,
            animation: google.maps.Animation.DROP,
            title: 'Drag to select location'
        });
        
        // Update coordinates when marker is dragged
        marker.addListener('dragend', function() {
            updateCoordinates(marker.getPosition());
        });
        
        // Update coordinates when map is clicked
        map.addListener('click', function(event) {
            marker.setPosition(event.latLng);
            updateCoordinates(event.latLng);
        });
        
        // Try to get user's current location
        if (navigator.geolocation) {
            navigator.geolocation.getCurrentPosition(
                function(position) {
                    const userLocation = {
                        lat: position.coords.latitude,
                        lng: position.coords.longitude
                    };
                    map.setCenter(userLocation);
                    marker.setPosition(userLocation);
                    updateCoordinates(userLocation);
                },
                function() {
                    // Use default location if geolocation fails
                    updateCoordinates(defaultCenter);
                }
            );
        } else {
            updateCoordinates(defaultCenter);
        }
    } catch (error) {
        console.error('Error initializing Google Maps:', error);
        showMapError('Failed to load Google Maps. Please check your API key configuration.');
        
        // Show specific error message about API key requirements
        setTimeout(() => {
            const errorDetails = currentLanguage === 'ar' 
                ? 'يرجى التحقق من:\n\n1. صحة API key\n2. تفعيل Maps JavaScript API\n3. تفعيل Places API\n4. تفعيل Geocoding API\n5. إزالة قيود HTTP referrer إذا كانت موجودة\n\nيمكنك التحقق من إعدادات API في Google Cloud Console.'
                : 'Please check:\n\n1. API key is valid\n2. Maps JavaScript API is enabled\n3. Places API is enabled\n4. Geocoding API is enabled\n5. Remove HTTP referrer restrictions if any\n\nYou can check API settings in Google Cloud Console.';
            console.error(errorDetails);
        }, 1000);
    }
}

function showMapError(message) {
    const mapElement = document.getElementById('map');
    if (mapElement) {
        const t = translations[currentLanguage];
        mapElement.innerHTML = `
            <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100%; padding: 20px; text-align: center; background: #f3f4f6; border-radius: 8px;">
                <div style="font-size: 3rem; margin-bottom: 15px;">📍</div>
                <p style="color: #6b7280; font-size: 1rem; margin-bottom: 10px;">${currentLanguage === 'ar' ? 'خريطة غير متاحة' : 'Map Unavailable'}</p>
                <p style="color: #9ca3af; font-size: 0.85rem; line-height: 1.5;">
                    ${currentLanguage === 'ar' 
                        ? 'يمكنك إدخال الموقع يدوياً في حقل النص أعلاه' 
                        : 'You can enter the location manually in the text field above'}
                </p>
                <p style="color: #9ca3af; font-size: 0.75rem; margin-top: 10px;">
                    ${currentLanguage === 'ar' 
                        ? 'ملاحظة: لإظهار الخريطة، يرجى إضافة مفتاح Google Maps API' 
                        : 'Note: To show the map, please add your Google Maps API key'}
                </p>
            </div>
        `;
    }
}

// Search for location on map - Make it globally available
window.searchLocation = function() {
    console.log('=== searchLocation called ===');
    const searchInput = document.getElementById('map-search-input');
    const searchText = searchInput ? searchInput.value.trim() : '';
    
    console.log('Search input element:', searchInput);
    console.log('Search text:', searchText);
    
    if (!searchText) {
        alert(currentLanguage === 'ar' ? 'يرجى إدخال مكان للبحث' : 'Please enter a location to search');
        return;
    }
    
    // Check if Google Maps is loaded
    console.log('Checking Google Maps API...');
    console.log('typeof google:', typeof google);
    console.log('google.maps:', typeof google !== 'undefined' ? google.maps : 'undefined');
    
    if (typeof google === 'undefined' || !google.maps) {
        const errorMsg = currentLanguage === 'ar' 
            ? 'خطأ: Google Maps غير محمّل. يرجى التحقق من إعدادات API key.\n\nتأكد من:\n1. تفعيل Maps JavaScript API\n2. تفعيل Places API\n3. تفعيل Geocoding API' 
            : 'Error: Google Maps not loaded. Please check API key settings.\n\nMake sure:\n1. Maps JavaScript API is enabled\n2. Places API is enabled\n3. Geocoding API is enabled';
        alert(errorMsg);
        console.error('Google Maps API not loaded');
        return;
    }
    
    // Check if map is initialized
    console.log('Checking map initialization...');
    console.log('map variable:', map);
    console.log('marker variable:', marker);
    console.log('geocoder variable:', geocoder);
    
    if (!map) {
        const errorMsg = currentLanguage === 'ar' 
            ? 'الخريطة غير مهيأة. يرجى الانتظار قليلاً أو تحديث الصفحة.' 
            : 'Map not initialized. Please wait a moment or refresh the page.';
        alert(errorMsg);
        console.error('Map not initialized');
        return;
    }
    
    if (!geocoder) {
        // Try to initialize geocoder if not already initialized
        try {
            console.log('Initializing geocoder...');
            geocoder = new google.maps.Geocoder();
            console.log('Geocoder initialized successfully');
        } catch (e) {
            console.error('Failed to initialize geocoder:', e);
            alert(currentLanguage === 'ar' 
                ? 'خطأ في تهيئة البحث. يرجى التحقق من إعدادات Google Maps API.\n\nتأكد من تفعيل Geocoding API في Google Cloud Console.' 
                : 'Error initializing search. Please check Google Maps API settings.\n\nMake sure Geocoding API is enabled in Google Cloud Console.');
            return;
        }
    }
    
    // Show loading state
    const searchBtn = document.getElementById('map-search-btn');
    if (searchBtn) {
        searchBtn.disabled = true;
        searchBtn.style.opacity = '0.6';
        searchBtn.innerHTML = '<span>⏳</span>';
    }
    
    // Try to search using Places API first, then fallback to Geocoding
    console.log('Starting search for:', searchText);
    
    // First try Places API if available
    if (placesService && google.maps.places) {
        console.log('Trying Places API search...');
        const request = {
            query: searchText,
            fields: ['geometry', 'formatted_address', 'name'],
            locationBias: { lat: 30.0444, lng: 31.2357, radius: 50000 } // Cairo area
        };
        
        placesService.findPlaceFromQuery(request, function(results, status) {
            console.log('Places API response - Status:', status);
            console.log('Places API response - Results:', results);
            
            if (status === google.maps.places.PlacesServiceStatus.OK && results && results[0]) {
                const place = results[0];
                if (place.geometry && place.geometry.location) {
                    const location = place.geometry.location;
                    
                    // Update map
                    if (map && marker) {
                        map.setCenter(location);
                        map.setZoom(15);
                        marker.setPosition(location);
                        updateCoordinates(location);
                    }
                    
                    // Update location input
                    const locationInput = document.getElementById('location-input');
                    if (locationInput) {
                        locationInput.value = place.formatted_address || place.name || searchText;
                        
                        // Visual feedback
                        locationInput.style.borderColor = '#3b82f6';
                        locationInput.style.backgroundColor = '#f0f9ff';
                        setTimeout(() => {
                            locationInput.style.borderColor = '';
                            locationInput.style.backgroundColor = '';
                        }, 1500);
                    }
                    
                    // Reset button
                    if (searchBtn) {
                        searchBtn.disabled = false;
                        searchBtn.style.opacity = '1';
                        searchBtn.innerHTML = '<span>🔍</span><span id="search-btn-text" style="display: none;">' + (currentLanguage === 'ar' ? 'بحث' : 'Search') + '</span>';
                    }
                    
                    // Clear search input
                    if (searchInput) {
                        searchInput.value = '';
                    }
                    
                    console.log('Search successful using Places API');
                    return;
                }
            }
            
            // If Places API failed, try Geocoding API
            console.log('Places API failed, trying Geocoding API...');
            tryGeocodingSearch();
        });
    } else {
        // If Places API not available, use Geocoding directly
        console.log('Places API not available, using Geocoding API...');
        tryGeocodingSearch();
    }
    
    function tryGeocodingSearch() {
        // Geocode the search text
        console.log('Starting geocoding for:', searchText);
        geocoder.geocode({
            address: searchText,
            region: 'eg', // Restrict to Egypt
            language: currentLanguage === 'ar' ? 'ar' : 'en'
        }, function(results, status) {
            console.log('Geocoding response - Status:', status);
            console.log('Geocoding response - Results:', results);
        // Reset button state
        if (searchBtn) {
            searchBtn.disabled = false;
            searchBtn.style.opacity = '1';
            searchBtn.innerHTML = '<span>🔍</span><span id="search-btn-text" style="display: none;">' + (currentLanguage === 'ar' ? 'بحث' : 'Search') + '</span>';
        }
        
        if (status === 'OK' && results && results[0]) {
            const location = results[0].geometry.location;
            
            // Update map
            if (map && marker) {
                map.setCenter(location);
                map.setZoom(15);
                marker.setPosition(location);
                updateCoordinates(location);
            }
            
            // Update location input with formatted address
            const locationInput = document.getElementById('location-input');
            if (locationInput) {
                locationInput.value = results[0].formatted_address;
                
                // Visual feedback
                locationInput.style.borderColor = '#3b82f6';
                locationInput.style.backgroundColor = '#f0f9ff';
                setTimeout(() => {
                    locationInput.style.borderColor = '';
                    locationInput.style.backgroundColor = '';
                }, 1500);
            }
            
            // Clear search input
            if (searchInput) {
                searchInput.value = '';
            }
        } else {
            let errorMsg = '';
            if (status === 'ZERO_RESULTS') {
                errorMsg = currentLanguage === 'ar' 
                    ? 'لم يتم العثور على المكان. يرجى المحاولة بكلمات مختلفة.' 
                    : 'Location not found. Please try different keywords.';
            } else if (status === 'OVER_QUERY_LIMIT') {
                errorMsg = currentLanguage === 'ar' 
                    ? 'تم تجاوز حد الاستعلامات. يرجى المحاولة لاحقاً.' 
                    : 'Query limit exceeded. Please try again later.';
            } else if (status === 'REQUEST_DENIED') {
                errorMsg = currentLanguage === 'ar' 
                    ? 'تم رفض الطلب. يرجى التحقق من إعدادات Google Maps API key.' 
                    : 'Request denied. Please check Google Maps API key settings.';
            } else if (status === 'INVALID_REQUEST') {
                errorMsg = currentLanguage === 'ar' 
                    ? 'طلب غير صحيح. يرجى إدخال اسم مكان صحيح.' 
                    : 'Invalid request. Please enter a valid location name.';
            } else {
                errorMsg = currentLanguage === 'ar' 
                    ? 'خطأ في البحث: ' + status + '. يرجى المحاولة مرة أخرى.' 
                    : 'Search error: ' + status + '. Please try again.';
            }
            alert(errorMsg);
            console.error('Geocoding failed:', status, 'Search text:', searchText);
        }
        });
    }
};

function updateCoordinates(position) {
    // Handle both google.maps.LatLng objects and plain objects
    let lat, lng;
    if (typeof position.lat === 'function') {
        // Google Maps LatLng object
        lat = position.lat();
        lng = position.lng();
    } else {
        // Plain object with lat/lng properties
        lat = position.lat;
        lng = position.lng;
    }
    
    // Update hidden inputs
    const latInput = document.getElementById('latitude-input');
    const lngInput = document.getElementById('longitude-input');
    if (latInput) latInput.value = lat;
    if (lngInput) lngInput.value = lng;
    
    // Update display
    const t = translations[currentLanguage];
    const coordsDisplay = document.getElementById('coordinates-display');
    if (coordsDisplay) {
        if (currentLanguage === 'ar') {
            coordsDisplay.textContent = `الإحداثيات: ${lat.toFixed(6)}, ${lng.toFixed(6)}`;
        } else {
            coordsDisplay.textContent = `Coordinates: ${lat.toFixed(6)}, ${lng.toFixed(6)}`;
        }
    }
    
    // Reverse geocode to get address and update location input
    // This ensures the address from map is always saved to dashboard
    if (geocoder) {
        let geocodeLocation;
        if (typeof position.lat === 'function') {
            geocodeLocation = position;
        } else {
            // For plain objects, create a LatLng object for geocoding
            geocodeLocation = new google.maps.LatLng(lat, lng);
        }
        
        geocoder.geocode({ 
            location: geocodeLocation,
            language: currentLanguage === 'ar' ? 'ar' : 'en' // Request address in user's language
        }, function(results, status) {
            if (status === 'OK' && results[0]) {
                const addressInput = document.getElementById('location-input');
                if (addressInput) {
                    // Always update the address from map (this will be saved to dashboard)
                    // This ensures the address from map is always used, even if user typed manually
                    const formattedAddress = results[0].formatted_address;
                    addressInput.value = formattedAddress;
                    
                    // Log for debugging
                    console.log('Location from map:', formattedAddress);
                    console.log('Coordinates:', lat, lng);
                    
                    // Visual feedback: briefly highlight the input to show it was updated
                    addressInput.style.borderColor = '#3b82f6';
                    addressInput.style.backgroundColor = '#f0f9ff';
                    setTimeout(() => {
                        addressInput.style.borderColor = '';
                        addressInput.style.backgroundColor = '';
                    }, 1500);
                }
            } else if (status === 'ZERO_RESULTS') {
                // If no address found, use coordinates as fallback
                const addressInput = document.getElementById('location-input');
                if (addressInput) {
                    const coordsText = `${lat.toFixed(6)}, ${lng.toFixed(6)}`;
                    // Only set if empty or if user hasn't typed anything
                    if (!addressInput.value || addressInput.value.trim() === '') {
                        addressInput.value = coordsText;
                        console.log('Using coordinates as location:', coordsText);
                    }
                }
            } else {
                console.warn('Geocoding failed:', status);
            }
        });
    }
}

function initializeApp() {
    setupLanguageSwitcher();
    setupFileUpload();
    setupAnalyzeButton();
    setupNewAnalysisButton();
    setupNotesInput();
    setupVoiceInput();
    setupMapSearch();
    
    // Initialize map - will be called by Google Maps API callback
    // Store the actual initMap function
    const actualInitMap = initMap;
    
    // Override the global initMap function to handle Google Maps API loading
    window.initMap = function() {
        // Check if Google Maps API is actually loaded
        if (typeof google !== 'undefined' && google.maps) {
            // Google Maps is loaded, call the actual initMap function
            actualInitMap();
        } else {
            // Google Maps not loaded, show fallback
            setTimeout(function() {
                const mapElement = document.getElementById('map');
                if (mapElement && !map) {
                    const t = translations[currentLanguage];
                    mapElement.innerHTML = `
                        <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100%; padding: 20px; text-align: center; background: #f3f4f6; border-radius: 8px;">
                            <div style="font-size: 3rem; margin-bottom: 15px;">📍</div>
                            <p style="color: #6b7280; font-size: 1rem; margin-bottom: 10px;">${currentLanguage === 'ar' ? 'خريطة غير متاحة' : 'Map Unavailable'}</p>
                            <p style="color: #9ca3af; font-size: 0.85rem; line-height: 1.5;">
                                ${currentLanguage === 'ar' 
                                    ? 'يمكنك إدخال الموقع يدوياً في حقل النص أعلاه' 
                                    : 'You can enter the location manually in the text field above'}
                            </p>
                        </div>
                    `;
                }
            }, 500);
        }
    };
    
    // Also try to initialize map after a delay if Google Maps API loads asynchronously
    setTimeout(function() {
        if (typeof google !== 'undefined' && google.maps && typeof map === 'undefined') {
            // Google Maps loaded but map not initialized yet
            actualInitMap();
        }
    }, 2000);
    
    // Check if map element exists and initialize fallback
    const mapElement = document.getElementById('map');
    if (mapElement) {
        // Fallback: if Google Maps doesn't load after 3 seconds, show error
        setTimeout(function() {
            if (!map) {
                // Check if map failed to initialize and no error message is shown
                const hasError = mapElement.querySelector('div[style*="flex"]');
                if (!hasError) {
                    showMapError('Google Maps API not available');
                }
            }
        }, 3000);
    }
    
    updateLanguage('ar');
}

// Normalize Egyptian Arabic text for better recognition and processing
function normalizeEgyptianArabic(text) {
    if (!text) return text;
    
    // Common Egyptian Arabic normalizations and dialect variations
    const replacements = {
        // Common word variations (final letter ه vs ة)
        'زباله': 'زبالة',
        'حفره': 'حفرة',
        'حادثه': 'حادثة',
        'مشكله': 'مشكلة',
        'قمامه': 'قمامة',
        'مخلفاته': 'مخلفات',
        'سرقه': 'سرقة',
        'اعتداءه': 'اعتداء',
        
        // Egyptian dialect specific words (common speech recognition errors)
        'زبالة': 'زبالة',
        'قمامة': 'قمامة',
        'حفرة': 'حفرة',
        'مطب': 'مطب',
        'حريق': 'حريق',
        'نار': 'نار',
        'دخان': 'دخان',
        
        // Common Egyptian Arabic dialect words
        'بايظ': 'بايظ',
        'مهدود': 'مهدود',
        'مكسور': 'مكسور',
        'واقف': 'واقف',
        'ماشي': 'ماشي',
        
        // Normalize spaces and punctuation
        '  ': ' ',  // Multiple spaces to single
        '   ': ' ', // Triple spaces
        '،': ',',
        '؛': ';',
        '\n\n': '\n', // Multiple newlines
    };
    
    let normalized = text;
    
    // Apply replacements
    for (const [old, new_] of Object.entries(replacements)) {
        normalized = normalized.replace(new RegExp(old, 'g'), new_);
    }
    
    // Remove extra whitespace
    normalized = normalized.trim();
    normalized = normalized.replace(/\s+/g, ' '); // Multiple spaces to single
    
    return normalized;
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
    const dashboardLink = document.getElementById('dashboard-link');
    if (dashboardLink) dashboardLink.textContent = t.dashboardLink;
    document.getElementById('upload-text').textContent = t.uploadText;
    document.getElementById('upload-hint').textContent = t.uploadHint;
    document.getElementById('location-label').textContent = t.locationLabel;
    document.getElementById('location-input').placeholder = t.locationPlaceholder;
    const locationHint = document.getElementById('location-hint');
    if (locationHint) locationHint.textContent = t.locationHint;
    const mapLabel = document.getElementById('map-label');
    if (mapLabel) mapLabel.textContent = t.mapLabel;
    const mapSearchInput = document.getElementById('map-search-input');
    if (mapSearchInput) mapSearchInput.placeholder = t.mapSearchPlaceholder;
    const searchBtnText = document.getElementById('search-btn-text');
    if (searchBtnText) searchBtnText.textContent = t.searchButton;
    const notesLabel = document.getElementById('notes-label');
    if (notesLabel) notesLabel.textContent = t.notesLabel;
    document.getElementById('notes-input').placeholder = t.notesPlaceholder;
    const notesHint = document.getElementById('notes-hint');
    if (notesHint) notesHint.textContent = t.notesHint;
    const voiceBtn = document.getElementById('voice-input-btn');
    if (voiceBtn) voiceBtn.title = t.voiceButtonTitle;
    
    // Update recognition language if listening
    // Always prioritize Egyptian Arabic (ar-EG) for better dialect support
    if (recognition && isListening) {
        try {
            if (lang === 'ar') {
                // Try Egyptian Arabic first (best for Egyptian dialect)
                recognition.lang = 'ar-EG';
            } else {
                recognition.lang = 'en-US';
            }
        } catch (e) {
            // Fallback to Saudi Arabic if Egyptian not supported
            if (lang === 'ar') {
                try {
                    recognition.lang = 'ar-SA';
                } catch (e2) {
                    // Last resort: Modern Standard Arabic
                    recognition.lang = 'ar';
                }
            }
        }
    }
    document.getElementById('analyze-text').textContent = t.analyzeText;
    document.getElementById('new-analysis-text').textContent = t.newAnalysisText;
    const viewDashboardText = document.getElementById('view-dashboard-text');
    if (viewDashboardText) viewDashboardText.textContent = t.viewDashboard;
    const suggestionTitle = document.getElementById('suggestion-title');
    if (suggestionTitle) suggestionTitle.textContent = t.suggestionTitle;
    
    // Update language buttons
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.dataset.lang === lang) {
            btn.classList.add('active');
        }
    });
    
    // Update direction
    document.documentElement.lang = lang;
    if (lang === 'ar') {
        document.body.setAttribute('dir', 'rtl');
    } else {
        document.body.setAttribute('dir', 'ltr');
    }
    
    // Update existing results if any
    if (document.getElementById('results-section') && document.getElementById('results-section').style.display !== 'none') {
        updateResultsLanguage(t);
    }
}

function updateResultsLanguage(t) {
    document.getElementById('result-title').textContent = t.resultTitle;
    document.getElementById('caption-title').textContent = t.captionTitle;
    document.getElementById('analysis-title').textContent = t.analysisTitle;
    document.getElementById('high-conf-title').textContent = t.highConfTitle;
    document.getElementById('moderate-conf-title').textContent = t.moderateConfTitle;
    document.getElementById('people-title').textContent = t.peopleTitle;
    document.getElementById('tools-title').textContent = t.toolsTitle;
    document.getElementById('objects-title').textContent = t.objectsTitle;
    document.getElementById('detailed-title').textContent = t.detailedTitle;
    document.getElementById('location-label-result').textContent = t.locationLabelResult;
    const departmentLabelResult = document.getElementById('department-label-result');
    if (departmentLabelResult) departmentLabelResult.textContent = t.departmentLabelResult;
    document.getElementById('notes-label-result').textContent = t.notesLabelResult;
    document.getElementById('timestamp-label').textContent = t.timestampLabel;
}

function setupFileUpload() {
    const uploadBox = document.getElementById('upload-box');
    const fileInput = document.getElementById('image-input');
    const analyzeBtn = document.getElementById('analyze-btn');
    
    uploadBox.addEventListener('click', () => fileInput.click());
    
    uploadBox.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadBox.classList.add('dragover');
    });
    
    uploadBox.addEventListener('dragleave', () => {
        uploadBox.classList.remove('dragover');
    });
    
    uploadBox.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadBox.classList.remove('dragover');
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFileSelect(files[0]);
        }
    });
    
    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFileSelect(e.target.files[0]);
        }
    });
}

function handleFileSelect(file) {
    if (!file.type.startsWith('image/')) {
        alert(translations[currentLanguage].errorText);
        return;
    }
    
    selectedImage = file;
    updateAnalyzeButtonState();
    
    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
        const uploadBox = document.getElementById('upload-box');
        uploadBox.style.backgroundImage = `url(${e.target.result})`;
        uploadBox.style.backgroundSize = 'cover';
        uploadBox.style.backgroundPosition = 'center';
        document.getElementById('upload-text').style.display = 'none';
        document.getElementById('upload-hint').style.display = 'none';
    };
    reader.readAsDataURL(file);
}

function updateAnalyzeButtonState() {
    const analyzeBtn = document.getElementById('analyze-btn');
    const notesInput = document.getElementById('notes-input');
    const notes = notesInput ? notesInput.value.trim() : '';
    
    // Enable button if image is selected OR notes are provided
    if (selectedImage || notes.length > 0) {
        analyzeBtn.disabled = false;
    } else {
        analyzeBtn.disabled = true;
    }
}

function setupAnalyzeButton() {
    const analyzeBtn = document.getElementById('analyze-btn');
    analyzeBtn.addEventListener('click', analyzeImage);
}

function setupNewAnalysisButton() {
    const newAnalysisBtn = document.getElementById('new-analysis-btn');
    newAnalysisBtn.addEventListener('click', () => {
        // Reset form
        selectedImage = null;
        document.getElementById('image-input').value = '';
        document.getElementById('location-input').value = '';
        document.getElementById('notes-input').value = '';
        document.getElementById('results-section').style.display = 'none';
        
        // Reset upload box
        const uploadBox = document.getElementById('upload-box');
        uploadBox.style.backgroundImage = '';
        document.getElementById('upload-text').style.display = 'block';
        document.getElementById('upload-hint').style.display = 'block';
        
        // Update button state
        updateAnalyzeButtonState();
    });
}

// Add event listener to notes input to enable/disable button
function setupNotesInput() {
    const notesInput = document.getElementById('notes-input');
    if (notesInput) {
        notesInput.addEventListener('input', updateAnalyzeButtonState);
    }
}

// Voice/Speech Recognition Setup
let recognition = null;
let isListening = false;

function setupVoiceInput() {
    const voiceBtn = document.getElementById('voice-input-btn');
    const notesInput = document.getElementById('notes-input');
    
    if (!voiceBtn || !notesInput) return;
    
    // Check if browser supports speech recognition
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    
    if (!SpeechRecognition) {
        voiceBtn.style.display = 'none';
        return;
    }
    
    // Initialize speech recognition
    recognition = new SpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;
    // Always use Egyptian Arabic (ar-EG) for Arabic, fallback to ar-SA if not supported
    // This ensures best support for Egyptian dialect
    if (currentLanguage === 'ar') {
        // Try Egyptian Arabic first (best for Egyptian dialect)
        try {
            recognition.lang = 'ar-EG'; // Arabic (Egyptian) - supports Egyptian dialect
        } catch (e) {
            // Fallback to Saudi Arabic if Egyptian not available
            recognition.lang = 'ar-SA';
        }
    } else {
        recognition.lang = 'en-US';
    }
    
    recognition.onstart = function() {
        isListening = true;
        voiceBtn.classList.add('listening');
        const voiceIcon = document.getElementById('voice-icon');
        const voiceStatus = document.getElementById('voice-status');
        if (voiceIcon) voiceIcon.textContent = '🔴';
        if (voiceStatus) {
            voiceStatus.textContent = translations[currentLanguage].voiceListening;
            voiceStatus.style.display = 'block';
        }
    };
    
    recognition.onresult = function(event) {
        let interimTranscript = '';
        let finalTranscript = '';
        
        for (let i = event.resultIndex; i < event.results.length; i++) {
            const transcript = event.results[i][0].transcript;
            if (event.results[i].isFinal) {
                finalTranscript += transcript + ' ';
            } else {
                interimTranscript += transcript;
            }
        }
        
        // Normalize Egyptian Arabic text if needed
        let processedText = finalTranscript;
        if (currentLanguage === 'ar' && finalTranscript) {
            // Normalize common Egyptian Arabic variations
            processedText = normalizeEgyptianArabic(finalTranscript);
        }
        
        // Update textarea with recognized text
        const currentText = notesInput.value;
        notesInput.value = currentText + processedText;
        
        // Trigger input event to update button state
        notesInput.dispatchEvent(new Event('input'));
        
        // Scroll to bottom of textarea
        notesInput.scrollTop = notesInput.scrollHeight;
    };
    
    recognition.onerror = function(event) {
        console.error('Speech recognition error:', event.error);
        isListening = false;
        voiceBtn.classList.remove('listening');
        const voiceIcon = document.getElementById('voice-icon');
        const voiceStatus = document.getElementById('voice-status');
        
        if (voiceIcon) voiceIcon.textContent = '🎤';
        if (voiceStatus) {
            let errorMsg = translations[currentLanguage].voiceError;
            if (event.error === 'not-allowed' || event.error === 'permission-denied') {
                errorMsg = translations[currentLanguage].voicePermissionDenied;
            }
            voiceStatus.textContent = errorMsg;
            setTimeout(() => {
                voiceStatus.style.display = 'none';
            }, 3000);
        }
        
        recognition.stop();
    };
    
    recognition.onend = function() {
        isListening = false;
        voiceBtn.classList.remove('listening');
        const voiceIcon = document.getElementById('voice-icon');
        const voiceStatus = document.getElementById('voice-status');
        if (voiceIcon) voiceIcon.textContent = '🎤';
        if (voiceStatus) {
            voiceStatus.style.display = 'none';
        }
    };
    
    // Toggle listening on button click
    voiceBtn.addEventListener('click', function() {
        if (isListening) {
            recognition.stop();
        } else {
            try {
                // Always prioritize Egyptian Arabic (ar-EG) for Arabic language
                // This provides best support for Egyptian dialect
                if (currentLanguage === 'ar') {
                    // Try ar-EG (Egyptian Arabic) first - best for Egyptian dialect
                    try {
                        recognition.lang = 'ar-EG';
                        console.log('Using Egyptian Arabic (ar-EG) for speech recognition');
                    } catch (e) {
                        // Fallback to ar-SA if ar-EG not supported
                        try {
                            recognition.lang = 'ar-SA';
                            console.log('Falling back to Saudi Arabic (ar-SA)');
                        } catch (e2) {
                            // Last resort: Modern Standard Arabic
                            recognition.lang = 'ar';
                            console.log('Using Modern Standard Arabic (ar)');
                        }
                    }
                } else {
                    recognition.lang = 'en-US';
                }
                recognition.start();
            } catch (error) {
                console.error('Error starting recognition:', error);
                // Try fallback languages if primary fails
                if (currentLanguage === 'ar') {
                    if (recognition.lang === 'ar-EG') {
                        // Try ar-SA if ar-EG failed
                        try {
                            recognition.lang = 'ar-SA';
                            recognition.start();
                            console.log('Retrying with Saudi Arabic (ar-SA)');
                        } catch (fallbackError) {
                            // Try Modern Standard Arabic
                            try {
                                recognition.lang = 'ar';
                                recognition.start();
                                console.log('Retrying with Modern Standard Arabic (ar)');
                            } catch (lastError) {
                                alert(translations[currentLanguage].voiceError);
                            }
                        }
                    } else {
                        alert(translations[currentLanguage].voiceError);
                    }
                } else {
                    alert(translations[currentLanguage].voiceError);
                }
            }
        }
    });
    
    // Update button title
    voiceBtn.title = translations[currentLanguage].voiceButtonTitle;
}

// Setup map search functionality
function setupMapSearch() {
    console.log('=== Setting up map search ===');
    const searchInput = document.getElementById('map-search-input');
    const searchBtn = document.getElementById('map-search-btn');
    
    console.log('Search input element:', searchInput);
    console.log('Search button element:', searchBtn);
    
    if (!searchInput || !searchBtn) {
        console.warn('Map search elements not found - retrying in 1 second...');
        setTimeout(setupMapSearch, 1000);
        return;
    }
    
    // Remove any existing event listeners by cloning elements
    const newSearchInput = searchInput.cloneNode(true);
    const newSearchBtn = searchBtn.cloneNode(true);
    searchInput.parentNode.replaceChild(newSearchInput, searchInput);
    searchBtn.parentNode.replaceChild(newSearchBtn, searchBtn);
    
    // Add event listener for Enter key
    newSearchInput.addEventListener('keypress', function(event) {
        if (event.key === 'Enter') {
            event.preventDefault();
            event.stopPropagation();
            console.log('Enter key pressed, calling searchLocation');
            if (window.searchLocation && typeof window.searchLocation === 'function') {
                window.searchLocation();
            } else {
                console.error('searchLocation function not available');
                alert(currentLanguage === 'ar' ? 'وظيفة البحث غير متاحة. يرجى تحديث الصفحة.' : 'Search function not available. Please refresh the page.');
            }
        }
    });
    
    // Add event listener for search button click
    newSearchBtn.addEventListener('click', function(event) {
        event.preventDefault();
        event.stopPropagation();
        console.log('Search button clicked, calling searchLocation');
        if (window.searchLocation && typeof window.searchLocation === 'function') {
            window.searchLocation();
        } else {
            console.error('searchLocation function not available');
            alert(currentLanguage === 'ar' ? 'وظيفة البحث غير متاحة. يرجى تحديث الصفحة.' : 'Search function not available. Please refresh the page.');
        }
    });
    
    console.log('Map search setup completed successfully');
    console.log('searchLocation function available:', typeof window.searchLocation === 'function');
}

async function analyzeImage() {
    const notesInput = document.getElementById('notes-input');
    const notes = notesInput ? notesInput.value.trim() : '';
    
    // Validate: need either image or notes
    if (!selectedImage && !notes) {
        alert(translations[currentLanguage].noImageError);
        return;
    }
    
    const analyzeBtn = document.getElementById('analyze-btn');
    const loader = document.getElementById('loader');
    const analyzeText = document.getElementById('analyze-text');
    
    // Show loading state
    analyzeBtn.disabled = true;
    loader.style.display = 'inline-block';
    analyzeText.textContent = translations[currentLanguage].analyzingText;
    
    const formData = new FormData();
    
    // Only append image if provided
    if (selectedImage) {
        formData.append('image', selectedImage);
    }
    
    // Get location from input (should be updated from map)
    const locationInput = document.getElementById('location-input');
    const locationValue = locationInput ? locationInput.value.trim() : '';
    
    // Get coordinates from map
    const latInput = document.getElementById('latitude-input');
    const lngInput = document.getElementById('longitude-input');
    const lat = latInput ? latInput.value : '';
    const lng = lngInput ? lngInput.value : '';
    
    // Log for debugging
    console.log('Sending form data:');
    console.log('  - location:', locationValue);
    console.log('  - latitude:', lat);
    console.log('  - longitude:', lng);
    console.log('  - notes:', notes);
    
    // Always send location (even if empty, backend will handle it)
    formData.append('location', locationValue);
    formData.append('notes', notes);
    formData.append('language', currentLanguage === 'ar' ? 'ar-eg' : 'en');
    
    // Add coordinates if available (from map)
    if (lat) formData.append('latitude', lat);
    if (lng) formData.append('longitude', lng);
    
    // Department is automatically determined by AI - no user input needed
    
    try {
        const response = await fetch('/api/analyze', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data);
        } else {
            throw new Error(data.error || translations[currentLanguage].errorText);
        }
    } catch (error) {
        alert(translations[currentLanguage].errorText + ': ' + error.message);
    } finally {
        analyzeBtn.disabled = false;
        loader.style.display = 'none';
        analyzeText.textContent = translations[currentLanguage].analyzeText;
    }
}

function displayResults(data) {
    const t = translations[currentLanguage];
    
    // Show results section
    document.getElementById('results-section').style.display = 'block';
    
    // Display image (if available)
    const imageElement = document.getElementById('result-image');
    const imagePreview = imageElement.parentElement;
    if (data.has_image && data.image) {
        imageElement.src = data.image;
        imagePreview.style.display = 'block';
    } else {
        imagePreview.style.display = 'none';
    }
    
    // Display caption or notes summary
    const captionText = document.getElementById('caption-text');
    if (data.has_image && data.caption) {
        captionText.textContent = data.caption;
        document.getElementById('caption-title').textContent = t.captionTitle;
    } else {
        captionText.textContent = data.notes || t.noNotes;
        document.getElementById('caption-title').textContent = currentLanguage === 'ar' ? 'الوصف:' : 'Description:';
    }
    
    // Display AI suggestion
    displaySuggestion(data);
    
    // Display analysis summary (hide if no image)
    const analysisBox = document.querySelector('.analysis-box');
    if (data.has_image && data.analysis && data.analysis.total_objects > 0) {
        analysisBox.style.display = 'block';
        document.getElementById('analysis-summary').textContent = data.analysis.summary;
        
        // Display classifications
        displayClassifications(data.analysis.high_confidence, 'high-confidence-list', 'high');
        displayClassifications(data.analysis.moderate_confidence, 'moderate-confidence-list', 'moderate');
        
        // Display detailed analysis
        displayDetailedSection(data.analysis.people, 'people-section', 'people-list', 'people');
        displayDetailedSection(data.analysis.tools, 'tools-section', 'tools-list', 'tools');
        displayDetailedSection(data.analysis.objects, 'objects-section', 'objects-list', 'objects');
    } else {
        analysisBox.style.display = 'none';
    }
    
    // Display metadata
    document.getElementById('location-value').textContent = data.location || t.noLocation;
    document.getElementById('department-value').textContent = getDepartmentName(data.department, currentLanguage);
    document.getElementById('notes-value').textContent = data.notes || t.noNotes;
    
    const timestamp = new Date(data.timestamp);
    document.getElementById('timestamp-value').textContent = timestamp.toLocaleString(currentLanguage === 'ar' ? 'ar-EG' : 'en-US');
    
    // Scroll to results
    document.getElementById('results-section').scrollIntoView({ behavior: 'smooth' });
}

function displaySuggestion(data) {
    const suggestionBox = document.getElementById('suggestion-box');
    const t = translations[currentLanguage];
    
    // Always show the assigned department (automatically determined by AI)
    if (!data.department) {
        suggestionBox.style.display = 'none';
        return;
    }
    
    suggestionBox.style.display = 'block';
    document.getElementById('suggestion-title').textContent = t.suggestionTitle;
    document.getElementById('suggested-department-name').textContent = getDepartmentName(data.department, currentLanguage);
    
    // Show confidence if available
    if (data.suggestion_confidence) {
        document.getElementById('suggestion-confidence').textContent = `${data.suggestion_confidence}% ${t.confidence}`;
        document.getElementById('suggestion-confidence').style.display = 'inline-block';
    } else {
        document.getElementById('suggestion-confidence').style.display = 'none';
    }
    
    document.getElementById('suggestion-hint').textContent = t.suggestionHint;
    
    // Display matched keywords
    const keywordsList = document.getElementById('matched-keywords-list');
    if (data.matched_keywords && data.matched_keywords.length > 0) {
        keywordsList.innerHTML = `<strong>${t.matchedKeywords}</strong> ` + data.matched_keywords.join(', ');
    } else {
        keywordsList.innerHTML = '';
    }
    
    // Hide apply button - department is automatically assigned
    const applyBtn = document.getElementById('apply-suggestion-btn');
    if (applyBtn) {
        applyBtn.style.display = 'none';
    }
}

function displayClassifications(items, containerId, confidenceLevel) {
    const container = document.getElementById(containerId);
    const t = translations[currentLanguage];
    container.innerHTML = '';
    
    if (!items || items.length === 0) {
        let message = '';
        if (confidenceLevel === 'high') {
            message = t.noHighConfidence || (currentLanguage === 'ar' ? 'لا توجد كائنات بثقة عالية (70% وأكثر)' : 'No high confidence objects (70%+) found');
        } else if (confidenceLevel === 'moderate') {
            message = t.noModerateConfidence || (currentLanguage === 'ar' ? 'لا توجد كائنات بثقة متوسطة (50% - 70%)' : 'No moderate confidence objects (50%-70%) found');
        } else {
            message = currentLanguage === 'ar' ? 'لا توجد كائنات' : 'No items';
        }
        
        container.innerHTML = `
            <div style="padding: 15px; background: #f9fafb; border-radius: 8px; border-left: 3px solid #e5e7eb;">
                <p style="color: var(--text-secondary); margin: 0 0 8px 0; font-size: 0.95rem;">${message}</p>
                <p style="color: #9ca3af; margin: 0; font-size: 0.85rem; line-height: 1.5;">
                    ${currentLanguage === 'ar' 
                        ? '💡 النموذج لم يكتشف أي كائنات بهذا المستوى من الثقة. قد تكون الصورة غير واضحة أو لا تحتوي على كائنات قابلة للتعرف عليها.' 
                        : '💡 The model did not detect any objects at this confidence level. The image may be unclear or may not contain recognizable objects.'}
                </p>
            </div>
        `;
        return;
    }
    
    items.forEach(item => {
        const div = document.createElement('div');
        div.className = 'classification-item';
        
        // Determine confidence color based on percentage
        let confidenceClass = 'confidence-low';
        if (item.confidence >= 70) {
            confidenceClass = 'confidence-high';
        } else if (item.confidence >= 40) {
            confidenceClass = 'confidence-medium';
        }
        
        div.innerHTML = `
            <div class="classification-content">
                <span class="class-name">${item.class}</span>
                <div class="confidence-display">
                    <span class="confidence-badge ${confidenceClass}">${item.confidence.toFixed(1)}%</span>
                    <div class="confidence-bar">
                        <div class="confidence-fill" style="width: ${item.confidence}%;" data-confidence="${item.confidence}"></div>
                    </div>
                </div>
            </div>
        `;
        container.appendChild(div);
    });
}

function displayDetailedSection(items, sectionId, listId, type) {
    const section = document.getElementById(sectionId);
    const list = document.getElementById(listId);
    
    if (items && items.length > 0) {
        section.style.display = 'block';
        list.innerHTML = '';
        
        items.forEach(item => {
            const div = document.createElement('div');
            div.className = 'classification-item';
            const confLevel = item.confidence >= 70 ? 'high' : item.confidence >= 50 ? 'moderate' : 'low';
            div.innerHTML = `
                <span class="class-name">${item.class}</span>
                <span class="confidence ${confLevel}">${item.confidence}%</span>
            `;
            list.appendChild(div);
        });
    } else {
        section.style.display = 'none';
    }
}

