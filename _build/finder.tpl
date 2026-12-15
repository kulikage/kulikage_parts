<div class="finder" id="finder-card">
        <h2>Find parts for your car</h2>
        <form id="finder" class="stack" style="gap:16px">
          <div class="finder-grid">
            <div class="field"><label for="f-make">Make</label><select id="f-make" class="select"><option>Dacia</option></select></div>
            <div class="field"><label for="f-model">Model</label><select id="f-model" class="select"><option>Duster II</option></select></div>
            <div class="field" style="grid-column:1 / -1"><label for="f-engine">Engine</label><select id="f-engine" class="select"><option>1.5 dCi · K9K 858</option></select></div>
          </div>
          <button class="btn btn-primary btn-lg" type="submit">Show matching parts <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
          <p id="finder-msg" class="form-msg" role="status"></p>
        </form>
        <div class="divider-text">or search by part number</div>
        <form id="oem-form" class="stack" style="gap:10px">
          <div class="search-row">
            <label for="oem-search" class="sr-only">OEM or part number</label>
            <input id="oem-search" class="input input-mono" type="search" placeholder="e.g. 144601FE0C" autocomplete="off">
            <button class="icon-btn" type="submit" aria-label="Search by part number"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></button>
          </div>
          <p id="oem-msg" class="form-msg" role="status"></p>
        </form></div>