package io.github.thezuzul.alea;

import android.app.Activity;
import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.util.Locale;

/**
 * Coquille Android de l'appli « Aléa » (tables aléatoires).
 * Affiche la page locale assets/index.html dans une WebView.
 * Aucun accès réseau : l'application n'a pas la permission Internet.
 */
public class MainActivity extends Activity {

    /** Messages système en français si le téléphone est en français, sinon en anglais. */
    static boolean fr() { return "fr".equals(Locale.getDefault().getLanguage()); }

    private static final int CHOIX_FICHIER = 1;
    private WebView vue;
    ValueCallback<Uri[]> rappelFichier;

    @Override
    protected void onCreate(Bundle etat) {
        super.onCreate(etat);
        vue = new WebView(this);
        setContentView(vue);

        WebSettings r = vue.getSettings();
        r.setJavaScriptEnabled(true);
        r.setDomStorageEnabled(true);          // sauvegarde locale (localStorage)
        r.setAllowFileAccess(true);
        r.setAllowContentAccess(false);
        r.setTextZoom(100);

        vue.addJavascriptInterface(new Fichiers(this), "AndroidFichiers");

        vue.setWebViewClient(new ClientLocal());
        vue.setWebChromeClient(new ClientFichiers(this));

        if (etat != null) vue.restoreState(etat);
        else vue.loadUrl("file:///android_asset/index.html");
    }

    /** Tout lien externe est ignoré : l'application reste locale. */
    private static class ClientLocal extends WebViewClient {
        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req) {
            return !"file".equals(req.getUrl().getScheme());
        }
    }

    /** Ouvre le sélecteur de fichiers d'Android pour l'import. */
    // Classes imbriquées statiques (sans référence implicite à l'activité) : plus simples à compiler.
    private static class ClientFichiers extends WebChromeClient {
        private final MainActivity a;
        ClientFichiers(MainActivity a) { this.a = a; }
        @Override
        public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> rappel, FileChooserParams params) {
            if (a.rappelFichier != null) a.rappelFichier.onReceiveValue(null);
            a.rappelFichier = rappel;
            Intent i = new Intent(Intent.ACTION_GET_CONTENT);
            i.addCategory(Intent.CATEGORY_OPENABLE);
            i.setType("*/*");
            i.putExtra(Intent.EXTRA_MIME_TYPES, new String[]{
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    "application/json", "application/octet-stream", "text/plain"});
            a.startActivityForResult(Intent.createChooser(i, fr() ? "Importer" : "Import"), CHOIX_FICHIER);
            return true;
        }
    }

    @Override
    protected void onActivityResult(int code, int resultat, Intent donnees) {
        if (code == CHOIX_FICHIER && rappelFichier != null) {
            Uri[] choix = null;
            if (resultat == RESULT_OK && donnees != null && donnees.getData() != null)
                choix = new Uri[]{donnees.getData()};
            rappelFichier.onReceiveValue(choix);
            rappelFichier = null;
            return;
        }
        super.onActivityResult(code, resultat, donnees);
    }

    @Override
    protected void onSaveInstanceState(Bundle etat) {
        super.onSaveInstanceState(etat);
        vue.saveState(etat);
    }

    @Override
    public void onBackPressed() {
        if (vue.canGoBack()) vue.goBack();
        else super.onBackPressed();
    }

    /** Passerelle appelée par la page pour enregistrer les exports dans « Téléchargements ». */
    private static class Fichiers {
        private final MainActivity a;
        Fichiers(MainActivity a) { this.a = a; }
        @JavascriptInterface
        public boolean enregistrer(String nom, String base64) {
            try {
                byte[] octets = Base64.decode(base64, Base64.DEFAULT);
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                    ContentValues v = new ContentValues();
                    v.put(MediaStore.Downloads.DISPLAY_NAME, nom);
                    v.put(MediaStore.Downloads.IS_PENDING, 1);
                    ContentResolver cr = a.getContentResolver();
                    Uri uri = cr.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                    try (OutputStream o = cr.openOutputStream(uri)) { o.write(octets); }
                    v.clear();
                    v.put(MediaStore.Downloads.IS_PENDING, 0);
                    cr.update(uri, v, null, null);
                } else {
                    File dossier = Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS);
                    dossier.mkdirs();
                    try (FileOutputStream o = new FileOutputStream(new File(dossier, nom))) { o.write(octets); }
                }
                a.annoncer((fr() ? "Enregistré dans Téléchargements : " : "Saved to Downloads: ") + nom);
                return true;
            } catch (Exception e) {
                a.annoncer((fr() ? "Échec de l'enregistrement : " : "Saving failed: ") + e.getMessage());
                return false;
            }
        }

        /** Couleur du bandeau choisie dans Paramètres : appliquée aussi aux barres système. */
        @JavascriptInterface
        public void couleurBarre(String hex) {
            try { a.runOnUiThread(new Barre(a, Color.parseColor(hex))); } catch (Exception e) { /* couleur illisible : ignorée */ }
        }
    }

    private static class Barre implements Runnable {
        private final MainActivity a;
        private final int c;
        Barre(MainActivity a, int c) { this.a = a; this.c = c; }
        @Override public void run() {
            // Barres système un peu plus sombres que le bandeau, comme le thème d'origine.
            int f = Color.rgb(Color.red(c) * 3 / 4, Color.green(c) * 3 / 4, Color.blue(c) * 3 / 4);
            a.getWindow().setStatusBarColor(f);
            a.getWindow().setNavigationBarColor(f);
        }
    }

    private void annoncer(String texte) {
        runOnUiThread(new Annonce(this, texte));
    }

    private static class Annonce implements Runnable {
        private final MainActivity a;
        private final String texte;
        Annonce(MainActivity a, String texte) { this.a = a; this.texte = texte; }
        @Override public void run() { Toast.makeText(a, texte, Toast.LENGTH_LONG).show(); }
    }
}
