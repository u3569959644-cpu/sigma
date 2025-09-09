import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        try:
            # Launch the browser
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context()

            # Open a new page
            page = await context.new_page()

            # Go to the YouTube login page
            await page.goto('https://accounts.google.com/signin')

            # Log in to YouTube
            await page.fill('input[name="identifier"]', 'your_email@example.com')
            await page.press('input[name="identifier"]', 'Enter')
            await page.wait_for_selector('input[name="password"]')
            await page.fill('input[name="password"]', 'your_password')
            await page.press('input[name="password"]', 'Enter')

            # Wait for login to complete
            await page.wait_for_selector('text=YouTube')

            # Go to the target video page
            await page.goto('https://www.youtube.com/watch?v=YOUR_VIDEO_ID')

            # Scroll down to load comments
            for _ in range(5):
                await page.evaluate('window.scrollBy(0, document.body.scrollHeight)')
                await asyncio.sleep(2)

            # Find the comment box and start spamming
            comment_text = "Your spam comment here!"

            for _ in range(10):  # Change the range to control the number of spam comments
                await page.click('ytd-comment-simplebox-renderer')
                await page.fill('ytd-comment-simplebox-renderer', comment_text)
                await page.press('ytd-comment-simplebox-renderer', 'Enter')
                await asyncio.sleep(1)  # Add a delay to avoid detection

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Close the browser
            await browser.close()

# Run the main function
asyncio.run(main())
