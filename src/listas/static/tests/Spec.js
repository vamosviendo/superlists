describe("Superlists JavaScript", () => {
  const inputId = "id_texto";
  const errorClass = "invalid-feedback";
  const inputSelector = `#${inputId}`;
  const errorSelector = `.${errorClass}`;
  let testDiv;
  let textInput;
  let errorMsg;

  beforeEach(() => {
    testDiv = document.createElement("div");
    testDiv.innerHTML = `
      <form>
        <input 
          id="${inputId}" 
          name="texto"
          class="form-control form-control-lg is-invalid"
          placeholder="Ingrese una tarea"
          value="Value as submitted"
          aria-describedby="id_texto_feedback"
          required
        />
        <div id="id_texto_feedback" class="${errorClass}">Mensaje de error</div>
      </form>
    `;
    document.body.appendChild(testDiv);
    textInput = document.querySelector(inputSelector);
    errorMsg = document.querySelector(errorSelector);
  });

  afterEach(() => {
    testDiv.remove();
  });

  it("should have a useful html fixture", () => {
    expect(errorMsg.checkVisibility()).toBe(true);
  });

  it("should hide error message on input", () => {
    initialize(inputSelector, errorSelector);
    textInput.dispatchEvent(new InputEvent("input"));

    expect(errorMsg.checkVisibility()).toBe(false);
  });

  it("should not hide error message before event is fired", () => {
    initialize(inputSelector, errorSelector);
    expect(errorMsg.checkVisibility()).toBe(true);
  })
});
