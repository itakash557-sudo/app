let currentTab = null;
let startTime = null;

// When tab changes
chrome.tabs.onActivated.addListener(async (activeInfo) => {
    const tab = await chrome.tabs.get(activeInfo.tabId);

    handleTabChange(tab.url);
});

// When URL changes inside tab
chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
    if (changeInfo.status === "complete") {
        handleTabChange(tab.url);
    }
});

function handleTabChange(url) {

    const now = Date.now();

    if (currentTab && startTime) {
        let timeSpent = (now - startTime) / 1000;

        sendData(currentTab, timeSpent);
    }

    // Detect app name
    if (url.includes("youtube.com")) {
        currentTab = "YouTube";
    } else if (url.includes("instagram.com")) {
        currentTab = "Instagram";
    } else if (url.includes("whatsapp.com")) {
        currentTab = "WhatsApp";
    } else {
        currentTab = "Other";
    }

    startTime = now;
}

// Send data to backend
function sendData(app, time) {
    fetch("http://localhost:8000/track", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            app: app,
            time: time
        })
    });
}