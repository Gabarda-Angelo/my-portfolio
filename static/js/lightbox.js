(function () {
    const imageSelector = "img:not(.media-lightbox__image)";
    const videoSelector = "video, iframe";
    let mediaItems = [];
    let currentIndex = 0;
    let startX = 0;

    function isInsideLightbox(element) {
        return Boolean(element.closest(".media-lightbox"));
    }

    function isVisible(element) {
        return Boolean(element.offsetWidth || element.offsetHeight || element.getClientRects().length);
    }

    function iframeEmbedUrl(src) {
        if (!src) {
            return "";
        }
        let url;
        try {
            url = new URL(src, window.location.href);
        } catch (error) {
            return src;
        }
        const host = url.hostname.replace("www.", "");
        const parts = url.pathname.split("/").filter(Boolean);
        let videoId = "";
        if (host === "youtu.be" && parts.length) {
            videoId = parts[0];
        } else if (host.includes("youtube.com")) {
            if (url.pathname === "/watch") {
                videoId = url.searchParams.get("v") || "";
            } else if (parts.length >= 2 && ["embed", "shorts"].includes(parts[0])) {
                videoId = parts[1];
            }
        }
        if (videoId) {
            return `https://www.youtube.com/embed/${videoId}?rel=0&origin=${encodeURIComponent(window.location.origin)}`;
        }
        return src;
    }

    function youtubeWatchUrl(src) {
        if (!src) {
            return "";
        }
        let url;
        try {
            url = new URL(src, window.location.href);
        } catch (error) {
            return src;
        }
        const parts = url.pathname.split("/").filter(Boolean);
        if (url.hostname.includes("youtube.com") && parts[0] === "embed" && parts[1]) {
            return `https://www.youtube.com/watch?v=${parts[1]}`;
        }
        return src;
    }

    function createModal() {
        if (document.querySelector(".media-lightbox")) {
            return;
        }

        const modal = document.createElement("div");
        modal.className = "media-lightbox";
        modal.setAttribute("aria-hidden", "true");
        modal.innerHTML = `
            <div class="media-lightbox__backdrop" data-lightbox-close></div>
            <div class="media-lightbox__dialog" role="dialog" aria-modal="true" aria-label="Media viewer">
                <div class="media-lightbox__toolbar">
                    <div class="media-lightbox__caption"></div>
                    <div class="media-lightbox__actions">
                        <button type="button" class="media-lightbox__zoom">Zoom</button>
                        <button type="button" class="media-lightbox__close" data-lightbox-close aria-label="Close">Close</button>
                    </div>
                </div>
                <button type="button" class="media-lightbox__nav media-lightbox__prev" aria-label="Previous media">‹</button>
                <div class="media-lightbox__stage"></div>
                <button type="button" class="media-lightbox__nav media-lightbox__next" aria-label="Next media">›</button>
            </div>
        `;
        document.body.appendChild(modal);

        modal.querySelectorAll("[data-lightbox-close]").forEach((button) => {
            button.addEventListener("click", closeLightbox);
        });
        modal.querySelector(".media-lightbox__prev").addEventListener("click", showPrevious);
        modal.querySelector(".media-lightbox__next").addEventListener("click", showNext);
        modal.querySelector(".media-lightbox__zoom").addEventListener("click", toggleZoom);
        modal.addEventListener("touchstart", (event) => {
            startX = event.changedTouches[0].clientX;
        }, { passive: true });
        modal.addEventListener("touchend", (event) => {
            const deltaX = event.changedTouches[0].clientX - startX;
            if (Math.abs(deltaX) > 50) {
                deltaX > 0 ? showPrevious() : showNext();
            }
        }, { passive: true });
    }

    function getMediaScope(trigger) {
        return trigger.closest("[data-lightbox-scope], article, .content-media-gallery, .reader-section, .cv-entry, .resource-card, .certificate-card") || document;
    }

    function collectMedia(scope) {
        const root = scope || document;
        const items = [];
        const seen = new Set();

        root.querySelectorAll(imageSelector).forEach((img) => {
            const isExtraMedia = Boolean(img.closest("[data-lightbox-extra]"));
            if (isInsideLightbox(img) || (!isExtraMedia && !isVisible(img))) {
                return;
            }
            const link = img.closest("a.image-link");
            const src = link ? link.getAttribute("href") : img.currentSrc || img.src;
            if (!src || seen.has(src)) {
                return;
            }
            seen.add(src);
            items.push({
                type: "image",
                src,
                title: img.getAttribute("alt") || img.getAttribute("title") || "Image",
                trigger: link || img,
            });
        });

        root.querySelectorAll(videoSelector).forEach((media) => {
            const isExtraMedia = Boolean(media.closest("[data-lightbox-extra]"));
            if (isInsideLightbox(media) || (!isExtraMedia && !isVisible(media))) {
                return;
            }
            const src = media.tagName.toLowerCase() === "iframe"
                ? media.getAttribute("src")
                : media.currentSrc || media.getAttribute("src");
            if (!src || seen.has(src)) {
                return;
            }
            seen.add(src);
            items.push({
                type: media.tagName.toLowerCase() === "iframe" ? "iframe" : "video",
                src: iframeEmbedUrl(src),
                title: media.getAttribute("title") || "Video",
                trigger: media,
            });
        });

        mediaItems = items;
    }

    function bindTriggers() {
        collectMedia(document);
        mediaItems.forEach((item) => {
            const trigger = item.trigger;
            if (trigger.dataset.lightboxBound === "true") {
                return;
            }
            trigger.dataset.lightboxBound = "true";
            trigger.classList.add("media-lightbox-trigger");

            if (item.type === "iframe") {
                const frameBox = trigger.closest(".video-frame") || trigger.parentElement;
                if (frameBox && frameBox.dataset.lightboxBound !== "true") {
                    frameBox.dataset.lightboxBound = "true";
                    frameBox.classList.add("media-lightbox-video-trigger");
                    const button = document.createElement("button");
                    button.type = "button";
                    button.className = "media-lightbox-video-button";
                    button.textContent = "View video";
                    frameBox.appendChild(button);
                    button.addEventListener("click", (event) => {
                        event.preventDefault();
                        event.stopPropagation();
                        openLightbox(trigger);
                    });
                }
                return;
            }

            trigger.addEventListener("click", (event) => {
                event.preventDefault();
                event.stopPropagation();
                openLightbox(trigger);
            });
        });
    }

    function openLightbox(trigger) {
        const scope = getMediaScope(trigger);
        collectMedia(scope);
        currentIndex = mediaItems.findIndex((item) => item.trigger === trigger);
        if (currentIndex < 0) {
            currentIndex = 0;
        }
        document.body.classList.add("media-lightbox-open");
        const modal = document.querySelector(".media-lightbox");
        modal.setAttribute("aria-hidden", "false");
        renderCurrent();
    }

    function closeLightbox() {
        const modal = document.querySelector(".media-lightbox");
        if (!modal) {
            return;
        }
        modal.setAttribute("aria-hidden", "true");
        modal.querySelector(".media-lightbox__stage").innerHTML = "";
        document.body.classList.remove("media-lightbox-open");
    }

    function renderCurrent() {
        const item = mediaItems[currentIndex];
        const modal = document.querySelector(".media-lightbox");
        const stage = modal.querySelector(".media-lightbox__stage");
        const caption = modal.querySelector(".media-lightbox__caption");
        const zoom = modal.querySelector(".media-lightbox__zoom");

        stage.innerHTML = "";
        stage.classList.remove("is-zoomed");
        caption.textContent = `${item.title} (${currentIndex + 1} of ${mediaItems.length})`;
        zoom.hidden = item.type !== "image";

        if (item.type === "image") {
            const image = document.createElement("img");
            image.className = "media-lightbox__image";
            image.src = item.src;
            image.alt = item.title;
            image.addEventListener("dblclick", toggleZoom);
            stage.appendChild(image);
            return;
        }

        if (item.type === "iframe") {
            const wrapper = document.createElement("div");
            wrapper.className = "media-lightbox__video-wrap";
            const iframe = document.createElement("iframe");
            iframe.src = item.src;
            iframe.title = item.title;
            iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
            iframe.allowFullscreen = true;
            iframe.referrerPolicy = "strict-origin-when-cross-origin";
            const fallback = document.createElement("a");
            fallback.className = "media-lightbox__video-fallback";
            fallback.href = youtubeWatchUrl(item.src);
            fallback.target = "_blank";
            fallback.rel = "noopener";
            fallback.textContent = "Open video on YouTube";
            wrapper.appendChild(iframe);
            wrapper.appendChild(fallback);
            stage.appendChild(wrapper);
            return;
        }

        const video = document.createElement("video");
        video.src = item.src;
        video.controls = true;
        video.autoplay = true;
        stage.appendChild(video);
    }

    function showPrevious() {
        if (!mediaItems.length) {
            return;
        }
        currentIndex = (currentIndex - 1 + mediaItems.length) % mediaItems.length;
        renderCurrent();
    }

    function showNext() {
        if (!mediaItems.length) {
            return;
        }
        currentIndex = (currentIndex + 1) % mediaItems.length;
        renderCurrent();
    }

    function toggleZoom() {
        const stage = document.querySelector(".media-lightbox__stage");
        if (stage) {
            stage.classList.toggle("is-zoomed");
        }
    }

    document.addEventListener("keydown", (event) => {
        const modal = document.querySelector(".media-lightbox");
        if (!modal || modal.getAttribute("aria-hidden") === "true") {
            return;
        }
        if (event.key === "Escape") {
            closeLightbox();
        }
        if (event.key === "ArrowLeft") {
            showPrevious();
        }
        if (event.key === "ArrowRight") {
            showNext();
        }
    });

    document.addEventListener("DOMContentLoaded", () => {
        createModal();
        bindTriggers();
    });
})();
