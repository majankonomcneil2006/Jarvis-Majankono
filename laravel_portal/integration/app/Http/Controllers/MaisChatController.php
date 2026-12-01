<?php
namespace App\Http\Controllers;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Log;
class MaisChatController extends Controller {
    public function index(){ return view('mais.dashboard'); }
    public function chat(Request $request){
        $data=$request->validate(['message'=>['required','string','max:12000'],'conversation_id'=>['nullable','integer','min:1']]);
        $url=rtrim(config('services.mais.url'),'/'); $token=config('services.mais.token');
        if(!$url || !$token) return response()->json(['error'=>'MAIS AI service is not configured.'],503);
        try {
            $r=Http::acceptJson()->withHeaders(['X-MAIS-Token'=>$token])->timeout(190)->post($url.'/api/chat/',$data);
            if(!$r->successful()) return response()->json(['error'=>$r->json('error','AI service error.')],$r->status());
            return response()->json($r->json());
        } catch (\Throwable $e) {
            Log::warning('MAIS Django service unavailable',['message'=>$e->getMessage()]);
            return response()->json(['error'=>'Could not connect to MAIS AI service.'],503);
        }
    }
}
