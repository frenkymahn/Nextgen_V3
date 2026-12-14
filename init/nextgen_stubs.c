#include <linux/kernel.h>
#include <linux/module.h>
#include <linux/sort.h>

int __weak kali_wifi_tx_root = 0;
EXPORT_SYMBOL(kali_wifi_tx_root);

void __weak sort_pivot(void *base, size_t num, size_t size,
                       int (*cmp_func)(const void *, const void *),
                       void (*swap_func)(void *, void *, int size))
{
    sort(base, num, size, cmp_func, swap_func);
}
EXPORT_SYMBOL(sort_pivot);
