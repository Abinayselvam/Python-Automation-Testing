from playwright.sync_api import Page, expect


def test_stage_modal_form(page: Page):

    page.set_content("""
        <button id="open-stage">Create Stage</button>

        <div id="stage-modal" hidden>
            <form id="stage-form">

                <label for="stage-name">Stage Name</label>
                <input id="stage-name" value="Old Stage">

                <label for="description">Description</label>
                <textarea id="description"></textarea>

                <label>
                    <input type="checkbox" id="active">
                    Active
                </label>

                <button type="submit">Save Stage</button>
            </form>

            <p id="result"></p>
        </div>

        <script>
            document.querySelector("#open-stage").onclick = () => {
                document.querySelector("#stage-modal").hidden = false;
            };

            document.querySelector("#stage-form").onsubmit = (event) => {
                event.preventDefault();

                const name = document.querySelector("#stage-name").value;
                const active = document.querySelector("#active").checked;

                document.querySelector("#result").textContent =
                    `Saved: ${name}, Active: ${active}`;
            };
        </script>
    """)

    # Open modal
    page.get_by_role("button", name="Create Stage").click()

    # Fill form - replaces Old Stage
    page.get_by_label("Stage Name").fill("Automation Stage")

    page.get_by_label("Description").fill(
        "Created through Playwright automation"
    )

    # Check checkbox
    page.get_by_label("Active").check()

    # Submit
    page.get_by_role("button", name="Save Stage").click()

    # Validate result
    expect(page.locator("#result")).to_have_text(
        "Saved: Automation Stage, Active: true"
    )