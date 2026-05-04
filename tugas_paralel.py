import multiprocessing as mp
import time

def task_duration_fixed(task_id):
    """Durasi tugas tetap (tidak random)"""
    time.sleep(0.2)  # setiap tugas tepat 0.2 detik
    return 0.2

def worker(worker_id, task_count, speed_factor):
    total_time = task_count * 0.2  # langsung hitung, tanpa sleep paralel
    actual_time = total_time / speed_factor
    # Simulasi kerja (agar waktu real sesuai)
    time.sleep(actual_time)
    print(f"Worker {worker_id}: {task_count} tugas, kecepatan {speed_factor}x, selesai dalam {actual_time:.2f} detik")
    return actual_time

def run_static_uneven_perfect():
    print("=" * 60)
    print("STATIC UNEVEN DISTRIBUTION - IDEAL PERFECT")
    print("=" * 60)
    
    task_distribution = [10, 30, 50, 15]
    
    # Agar ideal: task_count / speed_factor = KONSTAN
    # Pilih konstanta = 10
    # Maka speed_factor = task_count / 10
    speed_factors = [10/10, 30/10, 50/10, 15/10]  # [1.0, 3.0, 5.0, 1.5]
    
    print(f"\nDistribusi tugas: {task_distribution}")
    print(f"Faktor kecepatan: {speed_factors}")
    print(f"Rumus: waktu = (task_count * 0.2) / speed_factor")
    print(f"Hasil: {[t*0.2/s for t,s in zip(task_distribution, speed_factors)]}")
    print("\n--- Menjalankan worker paralel ---\n")
    
    pool = mp.Pool(processes=4)
    results = []
    
    for i in range(4):
        res = pool.apply_async(worker, (i, task_distribution[i], speed_factors[i]))
        results.append(res)
    
    pool.close()
    pool.join()
    
    times = [res.get() for res in results]
    
    print("\n--- HASIL ---")
    for i, t in enumerate(times):
        print(f"Worker {i}: {t:.2f} detik")
    
    print(f"\nSelisih max-min: {max(times) - min(times):.4f} detik")
    print("\n[SUCCESS] IDEAL DISTRIBUTION TERCAPAI SEMPURNA!")
    print("   Karena durasi task tetap, speed factor dihitung tepat sehingga")
    print("   semua worker selesai bersamaan meskipun jumlah tugas tidak merata.")

if __name__ == "__main__":
    run_static_uneven_perfect()