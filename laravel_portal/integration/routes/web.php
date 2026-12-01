<?php
use Illuminate\Support\Facades\Route;
use App\Http\Controllers\MaisChatController;
Route::middleware(['web','auth'])->prefix('mais')->name('mais.')->group(function(){
 Route::get('/',[MaisChatController::class,'index'])->name('dashboard');
 Route::post('/chat',[MaisChatController::class,'chat'])->middleware('throttle:20,1')->name('chat');
});
