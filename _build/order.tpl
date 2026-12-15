<form id="order-form" class="card card-pad stack" style="gap:18px" action="https://formspree.io/f/xkobvoba" data-ajax method="POST">
      <input type="hidden" name="_subject" value="Order request — kulikage.parts">
      <div class="form-grid">
        <div class="field"><label for="o-name">Name</label><input id="o-name" class="input" name="name" required autocomplete="name"></div>
        <div class="field"><label for="o-company">Company <span style="font-weight:400">(optional)</span></label><input id="o-company" class="input" name="company" autocomplete="organization"></div>
        <div class="field"><label for="o-email">Email</label><input id="o-email" class="input" type="email" name="email" required autocomplete="email"></div>
        <div class="field"><label for="o-country">Country</label><input id="o-country" class="input" name="country" required autocomplete="country-name"></div>
        <div class="field"><label for="region">EUR / USD</label><select name="currency" class="select" id="region"><option>EUR</option><option>USD</option></select></div>
        <div class="field span-all"><label for="o-sku">Product</label>
          <select id="o-sku" class="select" name="product">
            @OPTIONS</select>
        </div>
        <div class="field"><label for="o-qty">Quantity</label><input id="o-qty" class="input" type="number" name="quantity" min="1" value="1"></div>
        <div class="field"><label for="o-vehicle">Vehicle / engine / VIN <span style="font-weight:400">(optional)</span></label><input id="o-vehicle" class="input" name="vehicle"></div>
        <div class="span-all"><label class="check"><input type="checkbox" id="o-trade" name="trade_account" value="yes">Trade account (workshop or parts store)</label></div>
        <div class="field span-all"><label for="o-msg">Message <span style="font-weight:400">(optional)</span></label><textarea id="o-msg" class="textarea" name="message"></textarea></div>
      </div>
      <button class="btn btn-primary btn-lg" type="submit">Send request</button>
      <p class="small-note"><a href="privacy.html">Privacy (EN)</a>.</p>
      <p class="form-msg" role="status"></p>
    </form>